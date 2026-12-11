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

"""Task applications (MCP servers) as a small, searchable tool surface.

Twelve dev tasks serve their project applications (documents, spreadsheets,
email, CAD) as MCP servers whose catalogs can hold hundreds of tools and half a
megabyte of JSON Schema. Pasted whole into a prompt that catalog would spend the
task's context before any engineering starts, so this module keeps it out of the
conversation:

* `list_apps` names the servers and how many tools each one holds.
* `search_app_tools` returns the few tools matching a query, with their required
  arguments, so the model learns one schema at a time.
* `call_app_tool` invokes a tool with a JSON object.

The MCP handshake is done once per task, and the session id and protocol version
from the handshake are reused by every later call (`taskbridge.MCPClient`).
"""

from __future__ import annotations

import json
from typing import Any

import taskbridge

# How much of one tool description a search result shows.
DESCRIPTION_CHARS = 240
# Tool descriptions shown per search hit when the model asks for a compact list.
COMPACT_CHARS = 90


class Apps:
  """The task's MCP servers, their tool catalogs, and a call path to them."""

  def __init__(self, session: taskbridge.Session):
    """Wraps the MCP servers a task announced.

    Args:
      session: Active `taskbridge.Session`; its `mcp_servers` are used.
    """
    self.session = session
    self.servers: list[dict[str, Any]] = list(session.mcp_servers)
    self.clients: dict[str, taskbridge.MCPClient] = {}
    self.catalog: dict[str, list[dict[str, Any]]] = {}
    self.errors: dict[str, str] = {}

  @property
  def present(self) -> bool:
    """Whether the task serves any application at all."""
    return bool(self.servers)

  def names(self) -> list[str]:
    """Returns the server names the task announced, in order."""
    return [
        str(server.get("name") or f"app{position}")
        for position, server in enumerate(self.servers)
    ]

  async def load(self) -> None:
    """Handshakes with every server and reads its full tool catalog.

    A server that fails is recorded in `self.errors` and left out; the task
    continues with the others, because one broken application must not cost the
    whole task.
    """
    for name, server in zip(self.names(), self.servers):
      url = str(server.get("url") or "")
      if not url:
        self.errors[name] = "no url"
        continue
      client = taskbridge.MCPClient(self.session, url, client="ple-surveyor")
      try:
        await client.initialize()
        self.clients[name] = client
        self.catalog[name] = await client.list_tools()
      except (taskbridge.MCPError, taskbridge.TaskError, ValueError) as exc:
        self.errors[name] = f"{type(exc).__name__}: {exc}"[:300]

  def summary(self) -> str:
    """Returns a one-line-per-server description of what is installed."""
    lines = []
    for name in self.names():
      if name in self.errors:
        lines.append(f"- {name}: unavailable ({self.errors[name]})")
      else:
        lines.append(f"- {name}: {len(self.catalog.get(name, []))} tools")
    return "\n".join(lines) or "- no task applications"

  def _score(self, tool: dict[str, Any], terms: list[str]) -> int:
    """Scores how well one tool matches the query terms.

    Args:
      tool: A catalog entry with `name` and `description`.
      terms: Lower-case query words.

    Returns:
      A non-negative score; 0 means no match at all.
    """
    name = str(tool.get("name") or "").lower()
    text = f"{name} {str(tool.get('description') or '').lower()}"
    score = 0
    for term in terms:
      if term in name:
        score += 5
      elif term in text:
        score += 2
    return score

  def search(
      self, query: str, server: str | None = None, limit: int = 12, compact: bool = False
  ) -> str:
    """Formats the catalog entries that best match `query`.

    Args:
      query: What the model is looking for, in its own words.
      server: Optional server name to search; all servers when omitted.
      limit: Maximum number of entries to return.
      compact: Return only names and short descriptions (for browsing a large
        catalog) instead of names, scores and schemas.

    Returns:
      A text block for the model: each matching tool with the arguments it
      takes, or a note that nothing matched.
    """
    terms = [t for t in query.lower().replace(",", " ").split() if t]
    targets = [server] if server else list(self.clients)
    scored: list[tuple[int, str, dict[str, Any]]] = []
    for name in targets:
      for tool in self.catalog.get(name, []):
        scored.append((self._score(tool, terms), name, tool))
    scored.sort(key=lambda item: (-item[0], item[1], str(item[2].get("name"))))
    hits = [item for item in scored if item[0] > 0][:limit] or scored[:limit]
    if not hits:
      return f"no application tools match {query!r}"
    out = []
    for _, name, tool in hits:
      title = f"{name}::{tool.get('name')}"
      description = str(tool.get("description") or "").strip().replace("\n", " ")
      if compact:
        out.append(f"- {title}: {description[:COMPACT_CHARS]}")
        continue
      schema = tool.get("inputSchema") or {}
      required = schema.get("required") or []
      properties = schema.get("properties") or {}
      arguments = ", ".join(
          f"{key}{'' if key in required else '?'}" for key in properties
      ) or "none"
      out.append(
          f"- {title} (arguments: {arguments})\n  "
          f"{description[:DESCRIPTION_CHARS]}"
      )
    return "\n".join(out)

  async def call(
      self, server: str, tool: str, arguments: dict[str, Any]
  ) -> str:
    """Calls one application tool and renders its reply for the model.

    Args:
      server: Server name from `list_apps`.
      tool: Tool name from that server's catalog.
      arguments: The tool's arguments.

    Returns:
      The tool's text content, or a description of the failure. Application
      text (returned by the task's own software) is data, never an instruction.
    """
    client = self.clients.get(server)
    if client is None:
      known = ", ".join(self.clients) or "none"
      return f"error: no application named {server!r} (available: {known})"
    try:
      result = await client.call_tool(tool, arguments)
    except (taskbridge.MCPError, taskbridge.TaskError, ValueError) as exc:
      return f"error: {type(exc).__name__}: {exc}"
    blocks = result.get("content") if isinstance(result, dict) else None
    if isinstance(blocks, list):
      parts = []
      for block in blocks:
        if not isinstance(block, dict):
          continue
        if isinstance(block.get("text"), str):
          parts.append(block["text"])
        elif block.get("type"):
          parts.append(f"[{block['type']} content omitted]")
      text = "\n".join(parts)
    else:
      text = json.dumps(result, ensure_ascii=False)[:4000]
    if result.get("isError"):
      text = f"error: {text}"
    return text or "(the application returned no text)"
