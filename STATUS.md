# STATUS

## What was built

A local-first Python CLI for registered nurses to log shifts, track worked
hours, and record continuing-education (CE) credits for state license renewal.

Files:
- `nurse_log.py` — CLI (stdlib only: argparse, json, csv, datetime)
- `test_nurse_log.py` — 7 pytest tests (date parsing, hour totals, CE gap math,
  end-to-end CLI + export)
- `README.md` — usage with copy-paste commands, credits Asdale Dynamics, LLC
- `LICENSE` — MIT, Copyright (c) 2026 Asdale Dynamics, LLC
- `idea.md` — product idea with VERDICT: BUILD
- `STATUS.md` — this file

Commands:
- `python3 nurse_log.py add-shift YYYY-MM-DD HOURS`
- `python3 nurse_log.py add-ce YYYY-MM-DD CREDITS PROVIDER`
- `python3 nurse_log.py list`
- `python3 nurse_log.py totals [--requirement N]`
- `python3 nurse_log.py export FILE.csv`
- `python3 nurse_log.py --storage PATH ...`

Storage: one JSON file (default `~/.nurse_shift_log.json`). No account, no API
key, no internet. No secrets or personal data in any file.

## How to run

```bash
python3 -m pytest -q            # run tests (7 passed)
python3 nurse_log.py add-shift 2026-01-10 12
python3 nurse_log.py add-ce 2026-01-11 4 "Provider Name"
python3 nurse_log.py totals --requirement 20
python3 nurse_log.py export log.csv
```

## Verification results

- `python3 -m pytest -q`: 7 passed, 0 failed
- Manual smoke test: add-shift, add-ce, totals, list, and CSV export all run
  correctly and produce valid CSV output
- No lint/typecheck tooling configured in this minimal project; code is
  stdlib-only and reviewed by inspection
- Python 3.13.5, pytest 9.1.1

## Known gaps

- No `--since`/`--until` date filtering on `list`/`export`
- CE requirement default is hardcoded to 20.0 via `--requirement`
- No edit/delete of existing entries (append-only log)
- Tests do not cover malformed numeric input or missing storage file creation
  paths beyond the empty-default case
