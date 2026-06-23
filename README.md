# Fixed Project Dynamo Log Report Task

This repository contains the repaired Harbor task in `log-report/`.

Key fixes:

- `task.toml` declares `artifacts = ["/app/report.json"]`.
- `environment/Dockerfile` uses a digest-pinned approved Python image and does not copy leaked solution files.
- `instruction.md` states the exact `/app/report.json` schema and required success criteria.
- `tests/test_outputs.py` validates the computed JSON values, not just file existence.
- `tests/test.sh` writes `/logs/verifier/reward.txt` and `/logs/verifier/ctrf.json`.
