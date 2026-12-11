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

"""A deterministic check of the shape of a task's deliverables.

The graders of these tasks fail a package for reasons that cost the model
nothing to fix once they are named: a missing file in the archive, a worksheet
whose header row does not match the template, an empty sheet, a PDF that will
not open, a drawing with no entities, a constraint register with fewer rows than
the statement says it scores. A model that has run out of patience does not
notice them, and every one of them zeroes a family.

This module turns the task statement into the few facts that can be checked
without knowing the answers - the deliverable paths it names, the files it says
must be in the archive, the number of constraint families it scores - and runs
one script inside the task container that reports, in the model's own language,
what is structurally missing. It reads only the task's own files: never `tests/`,
a verifier or a grader.

Nothing here is task specific: the statement supplies the paths and names, the
templates the workbooks copy supply the headers, and the corpora supply the
documents a register cites.
"""

from __future__ import annotations

import json
import re
import shlex
from typing import Any

import taskbridge

# Absolute paths a statement uses for deliverables.
PATH = re.compile(r"/(?:app|filesystem|files|workspace|mnt)/[\w./+@-]+")
# File names the statement puts in backticks (`lateral_schedule.xlsx`).
NAME = re.compile(r"`([^`\n]{1,120})`")
# "the fraction of the 36 constraint families", "22 hard families", "one family"
FAMILIES = re.compile(r"(\d+)\s+(?:[a-z-]+\s+){0,2}famil(?:y|ies)", re.I)
# Suffixes worth checking inside a deliverable.
SUFFIXES = (
    ".xlsx", ".xlsm", ".dxf", ".pdf", ".md", ".csv", ".json", ".docx",
    ".py", ".ifc", ".svg", ".png", ".txt", ".yaml", ".yml",
)
# Paths in the statement that are documents to read, not deliverables.
NOT_DELIVERABLE = re.compile(r"templates?/|library/|project/|\.\.\.", re.I)

CHECKER = r'''
import io, json, os, re, sys, zipfile

cfg = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                  "surveyor_contract.json")))
root = cfg["workdir"]
gaps, info = [], []


def gap(text):
  gaps.append(text)


def note(text):
  info.append(text)


def norm(text):
  return re.sub(r"[^a-z0-9]", "", str(text).lower())


def rows_of(path):
  """Yields (header, data_rows) for one .xlsx."""
  import openpyxl
  wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
  out = {}
  for name in wb.sheetnames:
    ws = wb[name]
    rows = []
    for row in ws.iter_rows(values_only=True):
      if any(c is not None and str(c).strip() != "" for c in row):
        rows.append(["" if c is None else str(c).strip() for c in row])
    header = rows[0] if rows else []
    out[name] = (header, rows[1:])
  wb.close()
  return out


def check_xlsx(label, path, template_headers):
  try:
    sheets = rows_of(path)
  except Exception as exc:
    gap("%s: cannot be opened as a workbook (%s: %s)" % (
        label, type(exc).__name__, exc))
    return
  note("%s sheets: %s" % (label, ", ".join(sheets)))
  for name, (header, data) in sheets.items():
    if not header:
      gap("%s / %s: no header row" % (label, name))
      continue
    if not data:
      gap("%s / %s: has the header row but no data rows" % (label, name))
    want = template_headers.get(name)
    if want and header:
      missing = [c for c in want if c not in header]
      if missing:
        gap("%s / %s: header must match the template; missing %s (yours: %s)"
            % (label, name, missing, header[:12]))
    if not want:
      note("%s / %s rows=%d header=%s" % (label, name, len(data), header[:12]))


def text_of(path):
  """Extracts text from a document for clause lookups; "" when it cannot."""
  low = path.lower()
  try:
    if low.endswith(".pdf"):
      import pymupdf
      with pymupdf.open(path) as doc:
        return "\n".join(page.get_text() for page in doc)
    if low.endswith(".docx"):
      with zipfile.ZipFile(path) as arch:
        xml = arch.read("word/document.xml").decode("utf-8", "replace")
      return re.sub(r"<[^>]+>", " ", xml)
    if low.endswith((".xlsx", ".xlsm")):
      return "\n".join("\t".join(r) for s in rows_of(path).values()
                       for r in [s[0]] + s[1])
    with open(path, "r", errors="replace") as handle:
      return handle.read()
  except Exception:
    return ""


def corpus():
  """Maps a normalised document id to its path, skipping deliverables."""
  found = {}
  for base, dirs, files in os.walk(root):
    dirs[:] = [d for d in dirs if d not in ("tests", "verifier", "grader",
                                            "output", "__pycache__")]
    for name in files:
      path = os.path.join(base, name)
      key = norm(os.path.splitext(name)[0])[:40]
      if key:
        found.setdefault(key, path)
  return found


def check_register(label, sheets, families, docs):
  rows = None
  for name, (header, data) in sheets.items():
    if name.lower() == "register" or "document" in [h.lower() for h in header]:
      rows = data
      break
  if rows is None:
    gap("%s: no register sheet with a 'document' column" % label)
    return
  if families and len(rows) < families:
    gap("%s: the register has %d rows but this task scores %d constraint "
        "families; a family counts only when its requirement is registered"
        % (label, len(rows), families))
  blank = [n for n, r in enumerate(rows) if not r[0].strip() or not r[1].strip()]
  if blank:
    gap("%s: %d register rows have an empty document or clause (first at row %d)"
        % (label, len(blank), blank[0] + 2))
  fat = []
  for n, row in enumerate(rows):
    numbers = re.findall(r"-?\d[\d.,]*", " ".join(row))
    if len(numbers) > 8:
      fat.append(n + 2)
  if fat:
    gap("%s: rows %s carry more than the eight numbers a row may hold; a wrong "
        "row costs precision" % (label, fat[:8]))
  cited = {}
  for row in rows:
    doc = row[0].strip()
    if doc:
      cited.setdefault(doc, set()).add(row[1].strip())
  unresolved = []
  for doc, clauses in list(cited.items())[:12]:
    key = norm(doc)[:40]
    candidates = []
    for size in (40, 30, 24, 18, 12):
      candidates = [path for candidate, path in docs.items()
                    if key[:size] and key[:size] in candidate]
      if candidates:
        break
    live = [p for p in candidates if "superseded" not in p.lower()
            and "/archive/" not in p.lower()]
    match = (live or candidates or [None])[0]
    if not match:
      unresolved.append(doc)
      continue
    if match.lower().count("superseded") or os.sep + "archive" + os.sep in match:
      gap("%s: cites %r, which resolves to the superseded/archived file %s"
          % (label, doc, os.path.basename(match)))
    body = text_of(match)
    if not body:
      continue
    missing = sorted(c for c in clauses
                     if c and not re.search(r"(?<![\d.])" + re.escape(c) + r"(?![\d])",
                                            body))
    if not missing:
      continue
    text = ("%s: %d of the clauses it cites in %s are not in that document "
            "(%s); a row whose clause does not appear there is a wrong row, and "
            "too many wrong rows void the register"
            % (label, len(missing), doc, missing[:6]))
    if len(missing) * 2 >= len(clauses):
      gap(text)
    else:
      note(text + " (check the numbering before trusting them)")
  if unresolved:
    note("%s: these document names match no file in the corpus: %s"
         % (label, unresolved[:6]))


def check_file(path, template_headers, label=None):
  low = path.lower()
  label = label or path.replace(root.rstrip("/") + "/", "")
  if not os.path.exists(path):
    gap("%s: missing" % label)
    return
  size = os.path.getsize(path)
  if size == 0:
    gap("%s: is empty" % label)
    return
  if low.endswith((".xlsx", ".xlsm")):
    check_xlsx(label, path, template_headers)
  elif low.endswith(".dxf"):
    try:
      import ezdxf
      doc = ezdxf.readfile(path)
      entities = list(doc.modelspace())
      layers = [layer.dxf.name for layer in doc.layers]
      note("%s: %d entities on layers %s" % (label, len(entities), layers[:12]))
      if len(entities) < 10:
        gap("%s: only %d entities; the drawing content the statement asks for "
            "is not there" % (label, len(entities)))
    except Exception as exc:
      gap("%s: cannot be opened as DXF (%s)" % (label, exc))
  elif low.endswith(".pdf"):
    try:
      import pymupdf
      with pymupdf.open(path) as doc:
        count = doc.page_count
        body = "".join(page.get_text() for page in doc)
      note("%s: %d pages, %d bytes, %d characters" % (label, count, size,
                                                        len(body)))
      if count < 1:
        gap("%s: no pages" % label)
      elif len(body) < 1500:
        gap("%s: %d pages and %d characters of text; the document the statement "
            "asks for is not in it" % (label, count, len(body)))
    except Exception as exc:
      gap("%s: cannot be opened as PDF (%s)" % (label, exc))
  elif low.endswith((".md", ".txt")):
    body = open(path, errors="replace").read()
    note("%s: %d characters" % (label, len(body)))
    if len(body) < 800:
      gap("%s: %d characters is too short for the narrative the statement asks "
          "for" % (label, len(body)))
  elif low.endswith(".json"):
    try:
      json.load(open(path))
    except Exception as exc:
      gap("%s: not valid JSON (%s)" % (label, exc))
  elif low.endswith(".py"):
    try:
      compile(open(path, errors="replace").read(), label, "exec")
    except Exception as exc:
      gap("%s: does not compile (%s)" % (label, exc))
  else:
    note("%s: %d bytes" % (label, size))


def main():
  families = cfg.get("families") or 0
  expected = [m.lower() for m in cfg.get("members") or []]
  docs = corpus()
  # A name the statement backticks may be an input document (read `task.md`)
  # rather than a file the archive must hold.
  inputs = {os.path.basename(path).lower() for path in docs.values()}
  expected = [name for name in expected if os.path.basename(name) not in inputs]
  template_headers = {}
  for base, _, files in os.walk(root):
    if os.path.basename(base).lower() != "templates":
      continue
    for name in files:
      if name.lower().endswith((".xlsx", ".xlsm")):
        path = os.path.join(base, name)
        try:
          template_headers.update({k: v[0] for k, v in rows_of(path).items()})
        except Exception:
          pass
  checked = []
  for path in cfg.get("paths") or []:
    if os.path.isdir(path):
      for name in sorted(os.listdir(path))[:20]:
        if not os.path.isdir(os.path.join(path, name)) and name.lower() in inputs:
          continue
        checked.append(os.path.join(path, name))
    else:
      checked.append(path)
  for path in checked:
    if os.path.isdir(path):
      continue
    if path.lower().endswith(".zip") and os.path.exists(path):
      try:
        with zipfile.ZipFile(path) as arch:
          names = [n for n in arch.namelist() if not n.endswith("/")]
      except Exception as exc:
        gap("%s: cannot be opened as a zip (%s)" % (path, exc))
        continue
      note("%s contains %s" % (os.path.basename(path), names[:20]))
      got = [os.path.basename(n).lower() for n in names]
      for want in expected:
        if os.path.basename(want) not in got:
          gap("%s: the statement says the archive holds %s and it is not in it"
              % (os.path.basename(path), want))
      for name in names[:40]:
        suffix = os.path.splitext(name.lower())[1]
        if suffix not in (".xlsx", ".xlsm", ".dxf", ".pdf", ".md", ".json",
                          ".csv", ".py"):
          continue
        try:
          with zipfile.ZipFile(path) as arch:
            data = arch.read(name)
        except Exception:
          continue
        temp = "/tmp/surveyor_member" + suffix
        with open(temp, "wb") as handle:
          handle.write(data)
        if suffix in (".xlsx", ".xlsm"):
          check_xlsx(name, temp, template_headers)
          try:
            if any(n.lower() == "register" for n in rows_of(temp)):
              check_register(name, rows_of(temp), families, docs)
          except Exception:
            pass
        else:
          check_file(temp, template_headers, label=name)
      continue
    if path.lower().endswith((".xlsx", ".xlsm")) and os.path.exists(path):
      check_xlsx(os.path.basename(path), path, template_headers)
      try:
        if any(n.lower() == "register" for n in rows_of(path)):
          check_register(os.path.basename(path), rows_of(path), families, docs)
      except Exception:
        pass
      continue
    check_file(path, template_headers)

  if not checked:
    note("the statement names no deliverable path; the model's summary is all "
         "there is to check")
  print("STRUCTURAL GAPS (%d)" % len(gaps))
  for line in gaps[:40]:
    print("- " + line)
  print("\nWHAT WAS FOUND")
  for line in info[:60]:
    print("- " + line)


main()
'''


def facts(instruction: str) -> dict[str, Any]:
  """Extracts the checkable contract from a task statement.

  Args:
    instruction: The task statement, as the harness received it.

  Returns:
    A dict with `paths` (deliverable paths), `members` (file names the archive
    must hold) and `families` (the number of constraint families it scores).
  """
  paths: list[str] = []
  for match in PATH.finditer(instruction):
    path = match.group(0).rstrip(".,;:)]}'\"")
    if NOT_DELIVERABLE.search(path):
      continue
    last = path.rsplit("/", 1)[-1]
    if "." not in last and not path.endswith("/"):
      continue
    if re.search(r"output|submission|deliver", path, re.I) or path.endswith("/"):
      paths.append(path)
  members = []
  for token in NAME.findall(instruction):
    token = token.strip().replace("output/", "")
    if token.lower().endswith(SUFFIXES) and "/" not in token:
      if "template" not in token.lower() and token.lower() != "submission.zip":
        members.append(token)
  numbers = [int(n) for n in FAMILIES.findall(instruction)]
  return {
      "paths": sorted(set(paths))[:12],
      "members": sorted(set(members))[:20],
      "families": max(numbers) if numbers else 0,
  }


async def check(
    session: taskbridge.Session, instruction: str, workdir: str
) -> str:
  """Runs the structural check inside the task container.

  Args:
    session: Active `taskbridge.Session` for the task.
    instruction: The task statement.
    workdir: The task's working directory in the container.

  Returns:
    The check's report, or an empty string when it could not run.
  """
  found = facts(instruction)
  payload = json.dumps({**found, "workdir": workdir}, ensure_ascii=False)
  quoted = shlex.quote(workdir)
  try:
    base = "/tmp"
    try:
      await session.write_file(f"{base}/surveyor_contract.json", payload)
    except taskbridge.TaskError:
      base = "/app/.surveyor"
      await session.write_file(f"{base}/surveyor_contract.json", payload)
    await session.write_file(f"{base}/surveyor_contract.py", CHECKER)
    result = await session.exec(
        f"cd {quoted} 2>/dev/null || cd /; python3 {base}/surveyor_contract.py"
        " 2>&1 | tail -160",
        timeout_sec=240,
    )
  except (taskbridge.TaskError, ValueError, OSError) as exc:
    await session.log(f"contract check skipped: {type(exc).__name__}: {exc}")
    return ""
  return (result.get("output") or "").strip()
