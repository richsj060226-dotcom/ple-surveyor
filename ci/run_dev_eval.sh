#!/usr/bin/env bash
# Dev-set runner for ple-surveyor. Called by .github/workflows/dev-eval.yml.
#
# Env:
#   HF_TOKEN         Hugging Face read token with access to
#                    google/physical-engineerings-last-exam
#   MODEL_API_KEY    key for the model used on this run (Gemini free tier key
#                    for gemini/*). Passed to the harness as GEMINI_API_KEY.
#   LOCAL_MODEL_API  model_api to use for this run, e.g. gemini/gemini-3.8-flash
#   TASKS            comma-separated task ids (empty = all 29)
#   TRIALS           tasks run in parallel (1 for a 16 GB runner)
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

# actions/checkout makes a shallow clone. The kit clones this repository's
# history for the build and failed with "git clone took longer than 300 s" on
# a shallow source, so take the full history first (the public entry is small).
git fetch --unshallow --tags 2>/dev/null || true

: "${LOCAL_MODEL_API:=gemini/gemini-3.5-flash-lite}"
: "${TASKS:=}"
: "${TRIALS:=1}"
export GEMINI_API_KEY="${MODEL_API_KEY:-${GEMINI_API_KEY:-}}"

echo "env: HF_TOKEN=${#HF_TOKEN} MODEL_API_KEY=${#MODEL_API_KEY} GEMINI_API_KEY=${#GEMINI_API_KEY} chars"

# Fail fast when the model key or model id is wrong: one cheap call here saves
# a full dev-set run that would only fail at grading time.
MODEL_ID="${LOCAL_MODEL_API#*/}"
if [ -n "${GEMINI_API_KEY}" ]; then
  PREFLIGHT=000
  for attempt in 1 2 3 4; do
    PREFLIGHT=$(curl -s -o /dev/null -w '%{http_code}' \
      -X POST "https://generativelanguage.googleapis.com/v1beta/models/${MODEL_ID}:generateContent" \
      -H 'Content-Type: application/json' \
      -H "x-goog-api-key: ${GEMINI_API_KEY}" \
      -d '{"contents":[{"parts":[{"text":"ping"}]}]}')
    echo "model preflight: ${MODEL_ID} -> HTTP ${PREFLIGHT} (attempt ${attempt})"
    [ "${PREFLIGHT}" = "200" ] && break
    [ "${PREFLIGHT}" = "429" ] || break
    sleep 20
  done
  if [ "${PREFLIGHT}" != "200" ]; then
    echo "::error::model preflight failed (HTTP ${PREFLIGHT}); check MODEL_API_KEY, the model id, or the free-tier quota"
    exit 1
  fi
fi

# Free disk: the task images are large.
if [ -d /usr/share/dotnet ]; then
  sudo rm -rf /usr/share/dotnet /usr/local/lib/android /opt/ghc /opt/hostedtoolcache/CodeQL || true
  sudo apt-get clean || true
fi
df -h /

curl -LsSf https://astral.sh/uv/install.sh | sh
export PATH="$HOME/.local/bin:$PATH"
uv tool install harbor==0.20.0 --with websockets

if [ ! -d kit/.git ]; then
  git clone --depth 1 https://github.com/google-research/ple.git kit
fi
(cd kit && uv sync --quiet || true)

# Point submission.yaml at the local model for this run. The committed file
# keeps the google-cloud model that will be submitted.
python - "$LOCAL_MODEL_API" <<'PY'
import pathlib, re, sys
path = pathlib.Path("submission.yaml")
text = path.read_text()
path.write_text(re.sub(r"(?m)^model_api: .*$", "model_api: " + sys.argv[1], text))
print(path.read_text())
PY

(cd kit && uv run python -m kit check ../ --no-smoke || echo "kit check is advisory here")

ARGS=(../ --trials "$TRIALS")
if [ -n "$TASKS" ]; then
  ARGS+=(--tasks "$TASKS")
fi
(cd kit && uv run python eval/run.py "${ARGS[@]}")

ls -R artifacts | head -50 || true
