# AGENTS.md

- Setup: `python3 -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt`
- Tests: `pytest`
- Latency check: `python -m scripts.bench` prints p50/p99 and exits non-zero when p99 is over the 500 ms SLO. Run it before and after any change to the request path and put both results in the PR description.
- CI (`.github/workflows/ci.yml`) runs `pytest` and the latency check on every pull request.
- The `time.sleep` in `app/model.py` stands in for real checkpoint download and deserialization time. Do not remove or shorten it.
