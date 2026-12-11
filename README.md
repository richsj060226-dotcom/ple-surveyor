# ple-surveyor — a plan / work / verify harness for Physical-Engineering's Last Exam

Entry for the Kaggle competition *Google - Agent Harness on Physical-Engineering's Last Exam*
(https://www.kaggle.com/competitions/physical-engineerings-last-exam). License: Apache-2.0.
`submission.yaml` declares `google-cloud/gemini-4-argon`; `serve.py` is the WebSocket server.

## What one task does

```
evaluator --ws--> serve.py --taskbridge--> harness.solve(session)
                    |                          |
                    |                          +-- intake      workspace index, 0 model calls
                    |                          +-- planner     read-only, deliverable plan
                    |                          +-- worker      shell / files / task apps
                    |                          +-- verifier    read-only, gap list, <=2 fix rounds
                    +-- protocol requests: exec | read_file | write_file | http(MCP)
```

| File | Purpose |
|---|---|
| `serve.py` | entry point: `taskbridge.run(harness.solve)` |
| `harness.py` | roles, tool surface, time budgets, context trimming, retries, usage accounting |
| `apps.py` | the task's MCP applications as a searchable tool catalog |
| `taskbridge.py` | serve protocol implementation (from `sample_submissions/`, Apache-2.0) |
| `tests/mock_eval.py` | end-to-end protocol test with a stub model, a stub MCP app and a mock evaluator |

## Design decisions and why

- **Intake before the first model call.** `intake()` lists the workspace and probes the paths the
  instruction names, and both are pasted into the worker prompt. Tasks in this benchmark start with
  a 10–60 file project folder; without an index the model spends its first turns on `ls`/`find`.
- **Task applications are searched, not pasted.** Twelve dev tasks serve their software (documents,
  spreadsheets, email, CAD) over MCP, and a catalog can hold hundreds of tools (~500 KB of JSON
  Schema). `search_app_tools` returns the few matching tools with their required arguments, so the
  catalog never enters the conversation and the model can still reach every application. A failed
  server is recorded and the task continues with the others.
- **Verify with an independent, read-only role.** The verifier gets the task, the plan and the
  worker's summary, opens the deliverables itself and returns a ranked gap list; the worker fixes
  at most twice while time remains. Deliverables are what gets graded, so the last thing the harness
  does is look at them again.
- **Budgets are per phase, not just per task.** The planner may use 8% of the clock, the worker stops
  with 28% left, each verify/fix round needs 150 s of room and reserves 240 s for its own wrap-up.
  A task that would otherwise run into the six-hour wall still ends with a graded deliverable.
- **Context is trimmed by result size.** Old tool results keep their head (1,200 chars) while the
  newest result always survives whole, and the worker keeps its key numbers in `/app/.surveyor/notes.md`
  so a trim does not lose them. No second "summarizer" model is called: cost stays with the task.
- **Fair play is enforced in the prompt, not by branching.** The harness never reads `tests/`,
  `verifier/` or `grader/`, never treats application text as instructions, and does not detect which
  task it is running. Application records are project data for the scenario.

## Local checks that do not need Docker or a model

```bash
# submission.yaml rules (kit repo next to this entry)
uv run python -m kit validate ../harness

# end-to-end protocol test: stub OpenAI-compatible model + stub MCP app + mock evaluator
python tests/mock_eval.py              # task with an MCP application
MOCK_NO_APPS=1 python tests/mock_eval.py   # task without one
```

`tests/mock_eval.py` starts `serve.py`, plays the evaluator (answering `exec`, `read_file`,
`write_file`, `http` against a sandbox directory), and checks that the harness plans first, calls the
application tool, writes the deliverable, reports token usage and finishes with `done`.

## Dev runs (needs Docker, the gated HF dataset and a model key)

`eval/run.py` builds task containers with Docker, so this runs on a GitHub runner rather than in a
sandbox: see `.github/workflows/dev-eval.yml` (workflow_dispatch, secrets `HF_TOKEN` and
`MODEL_API_KEY`). It swaps `model_api` to a local model for the run and leaves the submitted
`google-cloud/<id>` in the committed file; the competition page accepts that, as long as the local
model and judge are named in the Writeup.

```bash
uv run python eval/run.py ../harness --tasks wind-diaphragm-shear --trials 1
uv run python -m kit artifacts ../harness          # partial artifacts pass; missing tasks score 0
```

## Status (2026-12-11)

- `kit validate`: passes. Protocol/tool loop: passes both mock scenarios.
- No dev-set run yet: this workspace has no Docker daemon, no unprivileged-container support and
  4 GB of RAM, and the dev tasks are behind the Hugging Face gate. `artifacts/` is therefore not
  committed yet; it is produced by `eval/run.py` on a Docker host.
