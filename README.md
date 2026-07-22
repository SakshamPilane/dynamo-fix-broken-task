# dynamo-fix-broken-task

Fixed Terminal-Bench 2 (Harbor) task `dynamo/log-report` for Handshake AI's Project Dynamo assessment "Fix the Broken Terminal-Bench Task".

The task: parse an Apache/NGINX combined-format access log at `/app/access.log` and write a JSON summary (`total_requests`, `unique_ips`, `top_path`) to `/app/report.json`.

## Layout

```
task.toml                    # Harbor task config (artifacts, metadata, timeouts)
instruction.md               # Agent-facing task prompt
environment/Dockerfile       # Pinned base image; seeds only the input log
environment/data/access.log  # Input fixture
solution/solve.sh            # Oracle entrypoint
solution/solve.py            # Reference solution
tests/test.sh                # Verifier entrypoint (reward.txt + ctrf.json to /logs/verifier/)
tests/test_outputs.py        # 4 pytest checks mapping 1:1 to the instruction's success criteria
```

## Defects fixed (from the broken original)

1. `task.toml` `artifacts` was a string with the wrong filename → TOML array `["/app/report.json"]`.
2. Dockerfile used floating `python:latest` → approved `python:3.13-slim-bookworm` pinned by `@sha256` digest.
3. A full reference solution (`environment/solution_hint.py`) was COPYed into the agent image → deleted.
4. Verifier only checked that the report file existed → rewrote to assert real values.
5. `test.sh` wrote reward to `/app/reward.txt` and produced no ctrf.json → writes `reward.txt` and `ctrf.json` to `/logs/verifier/`.
6. Vague instruction → rewritten with absolute output path, exact JSON schema, numbered success criteria, and the mandatory timeout line.
7. Instruction / artifacts / verifier / solution disagreed on the output path → all unified on `/app/report.json`.

## Verification

- `harbor run -p . --agent oracle` → reward **1.0**
- `harbor run -p . --agent nop` → reward **0.0**
- Agent image contains no solution or test files (`/app` holds only `access.log`).
