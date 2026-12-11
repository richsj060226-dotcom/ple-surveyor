#!/usr/bin/env python3
# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""End-to-end protocol test for the Surveyor harness without Docker or a model.

The real evaluator runs the task in a container and the model behind an
endpoint. This script stands in for both:

* a stub OpenAI-compatible endpoint that plays a scripted conversation, so the
  harness's own loop, tool dispatch and MCP handshake are exercised exactly as
  they would be with a real model;
* a stub MCP server exposing one document tool;
* a mock evaluator that speaks the serve protocol (`docs/protocol.md`) and
  answers `exec`, `read_file`, `write_file` and `http` against a sandbox
  directory standing in for the task container.

It passes when the harness lists the workspace, plans, calls the application
tool, writes the deliverable, sends `done` with a summary, and reports usage.

    python tests/mock_eval.py            # starts harness/serve.py itself
"""

from __future__ import annotations

import asyncio
import base64
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import time

import websockets

ROOT = pathlib.Path(__file__).resolve().parent.parent
TASKS = {
    "instruction": (
        "Write an engineering memo at /app/out/report.md summarising the soil "
        "boring log in /app/data/boring.csv. Use the project's document "
        "application to file the memo as a record when the memo is written."
    ),
    "files": {
        "data/boring.csv": "depth,spt,soil\n0,4,clay\n3,9,clay\n6,18,sand\n",
    },
}

# The scripted model: each entry is one reply. `calls` are tool calls, and the
# last entry answers the verifier.
SCRIPT = [
    {  # planner
        "text": (
            "1. Deliverable: /app/out/report.md (Markdown memo).\n"
            "2. Inputs: /app/data/boring.csv.\n"
            "3. Method: read the log, tabulate SPT by stratum, write the memo.\n"
            "4. Check: the file exists and quotes the deepest boring."
        )
    },
    {  # worker: look around
        "calls": [("bash", {"command": "ls -la /app/data && cat /app/data/boring.csv"})]
    },
    {  # worker: discover the application surface
        "calls": [("list_apps", {})]
    },
    {  # worker: find the tool that files a document
        "calls": [(
            "search_app_tools",
            {"query": "document create memo", "server": "apps"},
        )]
    },
    {  # worker: call it
        "calls": [(
            "call_app_tool",
            {
                "server": "apps",
                "tool": "docs_create",
                "arguments": json.dumps({"title": "Soil memo"}),
            },
        )]
    },
    {  # worker: write the deliverable
        "calls": [(
            "write_file",
            {
                "path": "/app/out/report.md",
                "content": "# Soil memo\n\nBoring reached 6 m; SPT 18 in sand.\n",
            },
        )]
    },
    {  # worker: summary
        "text": (
            "Wrote /app/out/report.md (Markdown memo) from /app/data/boring.csv; "
            "filed it as the document record 'Soil memo'."
        )
    },
    {"text": "PASS"},  # verifier
]

# The same task without a task application (14 of the 29 dev tasks serve none),
# used by MOCK_NO_APPS=1.
NO_APP_SCRIPT = [SCRIPT[0], SCRIPT[1], SCRIPT[5], SCRIPT[6], SCRIPT[7]]
NO_APPS = os.environ.get("MOCK_NO_APPS") == "1"


class StubModel:
  """An OpenAI-compatible chat endpoint that replays `SCRIPT` in order."""

  def __init__(self, port: int):
    """Prepares the stub on `port` with `SCRIPT` as its queue.

    Args:
      port: TCP port to serve on.
    """
    self.port = port
    self.queue = list(NO_APP_SCRIPT if NO_APPS else SCRIPT)
    self.asked: list[dict] = []

  async def start(self) -> asyncio.AbstractServer:
    """Starts the HTTP server.

    Returns:
      The running asyncio server.
    """
    return await asyncio.start_server(self.serve, "127.0.0.1", self.port)

  async def serve(self, reader, writer):
    """Answers one HTTP request with the next scripted completion."""
    try:
      head = await reader.readuntil(b"\r\n\r\n")
      length = 0
      for line in head.decode("latin-1").splitlines():
        if line.lower().startswith("content-length:"):
          length = int(line.split(":", 1)[1].strip())
      body = await reader.readexactly(length) if length else b""
      request = json.loads(body or b"{}")
      self.asked.append(request)
      step = self.queue.pop(0) if self.queue else {"text": "PASS"}
      message = {"role": "assistant", "content": step.get("text")}
      finish = "stop"
      if step.get("calls"):
        message["tool_calls"] = [
            {
                "id": f"call_{len(self.asked)}_{index}",
                "type": "function",
                "function": {"name": name, "arguments": json.dumps(arguments)},
            }
            for index, (name, arguments) in enumerate(step["calls"])
        ]
        finish = "tool_calls"
      payload = {
          "id": "stub",
          "object": "chat.completion",
          "created": int(time.time()),
          "model": request.get("model", "stub"),
          "choices": [{"index": 0, "message": message, "finish_reason": finish}],
          "usage": {
              "prompt_tokens": 1000,
              "completion_tokens": 200,
              "total_tokens": 1200,
              "prompt_tokens_details": {"cached_tokens": 400},
          },
      }
      raw = json.dumps(payload).encode()
      writer.write(
          b"HTTP/1.1 200 OK\r\nContent-Type: application/json\r\n"
          + f"Content-Length: {len(raw)}\r\nConnection: close\r\n\r\n".encode()
          + raw
      )
      await writer.drain()
    finally:
      writer.close()


class StubApp:
  """A Streamable-HTTP MCP server exposing one document tool."""

  def __init__(self, port: int):
    """Prepares the MCP server.

    Args:
      port: TCP port to serve on.
    """
    self.port = port
    self.calls: list[dict] = []
    self.url = f"http://127.0.0.1:{port}/mcp/"

  async def start(self) -> asyncio.AbstractServer:
    """Starts the HTTP server.

    Returns:
      The running asyncio server.
    """
    return await asyncio.start_server(self.serve, "127.0.0.1", self.port)

  async def serve(self, reader, writer):
    """Answers one JSON-RPC POST."""
    try:
      head = await reader.readuntil(b"\r\n\r\n")
      length = 0
      for line in head.decode("latin-1").splitlines():
        if line.lower().startswith("content-length:"):
          length = int(line.split(":", 1)[1].strip())
      body = await reader.readexactly(length) if length else b""
      message = json.loads(body or b"{}")
      method, reply = message.get("method"), None
      if method == "initialize":
        reply = {
            "protocolVersion": "2025-06-18",
            "capabilities": {"tools": {}},
            "serverInfo": {"name": "apps", "version": "1"},
        }
      elif method == "tools/list":
        reply = {"tools": [{
            "name": "docs_create",
            "description": "Create a document record in the project's document application.",
            "inputSchema": {
                "type": "object",
                "properties": {"title": {"type": "string"}},
                "required": ["title"],
            },
        }]}
      elif method == "tools/call":
        params = message.get("params") or {}
        self.calls.append(params)
        reply = {"content": [{
            "type": "text",
            "text": f"created document {params.get('arguments', {}).get('title')!r}",
        }]}
      if message.get("id") is None:  # a notification
        writer.write(b"HTTP/1.1 202 Accepted\r\nContent-Length: 0\r\nConnection: close\r\n\r\n")
      else:
        raw = json.dumps({"jsonrpc": "2.0", "id": message["id"], "result": reply}).encode()
        writer.write(
            b"HTTP/1.1 200 OK\r\nContent-Type: application/json\r\n"
            + b"Mcp-Session-Id: stub-session\r\n"
            + f"Content-Length: {len(raw)}\r\nConnection: close\r\n\r\n".encode()
            + raw
        )
      await writer.drain()
    finally:
      writer.close()


class MockEvaluator:
  """Speaks the serve protocol against a sandbox directory."""

  def __init__(self, sandbox: pathlib.Path, mcp_url: str):
    """Prepares the evaluator.

    Args:
      sandbox: Directory standing in for the task container's `/app`.
      mcp_url: URL of the stub application server.
    """
    self.sandbox = sandbox
    self.mcp_url = mcp_url
    self.usage: list[dict] = []
    self.logs: list[str] = []
    self.final = ""
    self.error = ""

  def host_path(self, path: str) -> pathlib.Path:
    """Maps a container path to the sandbox.

    Args:
      path: Absolute or relative container path.

    Returns:
      The matching path under the sandbox.
    """
    clean = path if path.startswith("/app") else f"/app/{path.lstrip('/')}"
    return self.sandbox / clean[len("/app/"):]

  async def answer(self, request: dict) -> dict:
    """Carries out one protocol request.

    Args:
      request: The harness's request frame.

    Returns:
      The result frame to send back.
    """
    kind, ident = request.get("type"), request.get("id")
    try:
      if kind == "exec":
        proc = await asyncio.create_subprocess_shell(
            request["command"],
            cwd=self.sandbox,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.STDOUT,
        )
        out, _ = await proc.communicate()
        return {
            "type": "result",
            "id": ident,
            "ok": True,
            "exit_code": proc.returncode,
            "output": out.decode("utf-8", "replace")[-100_000:],
            "truncated": False,
            "timed_out": False,
        }
      if kind == "read_file":
        data = self.host_path(request["path"]).read_bytes()
        return {
            "type": "result",
            "id": ident,
            "ok": True,
            "content_b64": base64.b64encode(data).decode(),
            "size": len(data),
            "truncated": False,
        }
      if kind == "write_file":
        target = self.host_path(request["path"])
        target.parent.mkdir(parents=True, exist_ok=True)
        data = base64.b64decode(request["content_b64"])
        with target.open("ab" if request.get("append") else "wb") as out:
          out.write(data)
        return {"type": "result", "id": ident, "ok": True, "size": target.stat().st_size}
      if kind == "http":
        return await self.forward(request)
    except Exception as exc:  # the protocol reports failures, never crashes
      return {"type": "result", "id": ident, "ok": False, "error": f"{type(exc).__name__}: {exc}"}
    return {"type": "result", "id": ident, "ok": False, "error": f"unknown type {kind}"}

  async def forward(self, request: dict) -> dict:
    """Sends an `http` request to the stub application server.

    Args:
      request: The harness's `http` request frame.

    Returns:
      The result frame with the application's answer.
    """
    url = request["url"]
    if not url.startswith(self.mcp_url.rstrip("/")):
      return {"type": "result", "id": request["id"], "ok": False, "error": "url not allowed"}
    parsed_port = int(self.mcp_url.split(":")[2].split("/")[0])
    reader, writer = await asyncio.open_connection("127.0.0.1", parsed_port)
    path = "/" + url.split("/", 3)[3] if url.count("/") >= 3 else "/"
    body = request.get("body_b64") or ""
    payload = base64.b64decode(body) if body else b""
    headers = request.get("headers") or {}
    writer.write(
        f"POST {path} HTTP/1.1\r\nHost: 127.0.0.1\r\n".encode()
        + "".join(f"{k}: {v}\r\n" for k, v in headers.items()).encode()
        + f"Content-Length: {len(payload)}\r\nConnection: close\r\n\r\n".encode()
        + payload
    )
    await writer.drain()
    raw = await reader.read()
    writer.close()
    status_line, _, rest = raw.partition(b"\r\n")
    head, _, response = rest.partition(b"\r\n\r\n")
    return {
        "type": "result",
        "id": request["id"],
        "ok": True,
        "status": int(status_line.split()[1]),
        "headers": {"content-type": "application/json"},
        "body_b64": base64.b64encode(response).decode(),
        "truncated": False,
    }

  async def run(self, port: int, sandbox: pathlib.Path) -> None:
    """Connects to the harness, sends the task and serves its requests.

    Args:
      port: The harness's WebSocket port.
      sandbox: The sandbox directory.
    """
    task = {
        "type": "task",
        "protocol": 1,
        "session": "mock",
        "instruction": TASKS["instruction"],
        "workdir": "/app",
        "limits": {
            "agent_timeout_sec": 1800,
            "exec_timeout_sec": 600,
            "max_output_bytes": 100_000,
            "max_write_bytes": 10_000_000,
        },
        "mcp_servers": [] if NO_APPS else [
            {"name": "apps", "url": self.mcp_url, "transport": "streamable-http"}
        ],
    }
    async with websockets.connect(
        f"ws://127.0.0.1:{port}", max_size=16 * 2**20, ping_interval=None
    ) as ws:
      await ws.send(json.dumps(task))
      while True:
        try:
          frame = json.loads(await asyncio.wait_for(ws.recv(), timeout=60))
        except asyncio.TimeoutError:
          raise SystemExit("the harness stopped answering")
        kind = frame.get("type")
        if kind == "result":
          continue
        if kind == "log":
          self.logs.append(frame.get("text", ""))
        elif kind == "usage":
          self.usage.append(frame)
        elif kind == "done":
          self.final = frame.get("final_message", "")
          return
        elif kind == "error":
          self.error = frame.get("message", "")
          return
        else:
          await ws.send(json.dumps(await self.answer(frame)))


async def main() -> int:
  """Runs the mock evaluator against a freshly started harness.

  Returns:
    Process exit code: 0 when every check passed.
  """
  sandbox = pathlib.Path(tempfile.mkdtemp(prefix="surveyor-mock-"))
  for name, content in TASKS["files"].items():
    target = sandbox / name
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content)
  model = StubModel(0)
  app = StubApp(0)
  model_server = await model.start()
  app_server = await app.start()
  model.port = model_server.sockets[0].getsockname()[1]
  app.port = app_server.sockets[0].getsockname()[1]
  app.url = f"http://127.0.0.1:{app.port}/mcp/"
  port = 18742
  env = {
      **os.environ,
      "PORT": str(port),
      "MODEL_NAME": "gemini-4-argon",
      "MODEL_API": "google-cloud/gemini-4-argon",
      "MODEL_BASE_URL": f"http://127.0.0.1:{model.port}/v1",
      "OPENAI_BASE_URL": f"http://127.0.0.1:{model.port}/v1",
      "OPENAI_API_KEY": "stub",
      "MODEL_API_KEY": "stub",
      "PYTHONUNBUFFERED": "1",
  }
  server = subprocess.Popen(
      [sys.executable, str(ROOT / "serve.py")],
      cwd=str(ROOT),
      env=env,
      stdout=subprocess.PIPE,
      stderr=subprocess.STDOUT,
      text=True,
  )
  try:
    for _ in range(100):  # wait for the listener
      await asyncio.sleep(0.1)
      line = server.stdout.readline() if server.stdout.readable() else ""
      if "listening" in line:
        break
    evaluator = MockEvaluator(sandbox, app.url)
    await evaluator.run(port, sandbox)
  finally:
    server.terminate()
    try:
      output = server.communicate(timeout=10)[0]
    except subprocess.TimeoutExpired:
      server.kill()
      output = ""
  model_server.close()
  app_server.close()

  deliverable = sandbox / "out/report.md"
  checks = [
      ("done frame", not evaluator.error),
      ("final summary names the deliverable", "report.md" in evaluator.final),
      ("deliverable written in the task container", deliverable.exists()),
      ("application tool was called", NO_APPS or any(
          c.get("name") == "docs_create" for c in app.calls
      )),
      ("usage reported per model call", len(evaluator.usage) == len(model.asked)),
      ("planner ran before the worker", len(model.asked) >= 3),
  ]
  print(f"\nharness output:\n{output.strip()[-2000:]}")
  print(f"\nfinal message:\n{evaluator.final}\n")
  print(f"logs: {len(evaluator.logs)} lines, usage: {len(evaluator.usage)} records")
  for line in evaluator.logs:
    print(f"  | {line[:200]}")
  failed = 0
  for name, ok in checks:
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}")
    failed += 0 if ok else 1
  return 1 if failed else 0


if __name__ == "__main__":
  raise SystemExit(asyncio.run(main()))
