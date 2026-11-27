# STATUS

## What was built

A local-first Python CLI for registered nurses to log shifts, track worked
hours, and record continuing-education (CE) credits for state license renewal.

Files:
- `nurse_log.py` — CLI (stdlib only: argparse, json, csv, datetime). Commands:
  `add-shift`, `add-ce`, `list`, `totals`, `export`. Testable helpers
  `total_shift_hours`, `total_ce_credits`, `ce_gap`, `sorted_shifts`,
  `sorted_ce`. Entries are date-sorted in list and export.
- `test_nurse_log.py` — 11 pytest tests covering date parsing, hour totals, CE
  gap math, empty-storage default, date ordering, and end-to-end CLI behavior.
- `README.md` — usage with copy-paste commands, install steps, JSON storage
  format, example workflow, credits Asdale Dynamics, LLC.
- `LICENSE` — MIT, Copyright (c) 2026 Asdale Dynamics, LLC.
- `idea.md` — product idea with VERDICT: BUILD.
- `STATUS.md` — this file.
- `.gitignore` — excludes `__pycache__`, `*.pyc`, `.env`, `.pytest_cache/`.

Storage: one JSON file (default `~/.nurse_shift_log.json`, overridable with
`--storage`). No account, no API key, no internet. No secrets or personal data
in any file.

## How to run

```bash
python3 -m pytest -q            # run tests (11 passed)
python3 nurse_log.py add-shift 2026-01-10 12
python3 nurse_log.py add-ce 2026-01-11 4 "Provider Name"
python3 nurse_log.py totals --requirement 20
python3 nurse_log.py list
python3 nurse_log.py export log.csv
```

Make executable first (optional): `chmod +x nurse_log.py`, then run
`./nurse_log.py ...`.

## Verification results

- `python3 -m pytest -q`: 11 passed, 0 failed
- Manual smoke test: add-shift, add-ce, totals, list (date-sorted), and CSV
  export all run correctly and produce valid CSV output
- Code is stdlib-only and reviewed by inspection; no lint/typecheck tooling
  configured in this minimal project
- Python 3.13.5, pytest 9.1.1
- Local-first confirmed: nothing written to the network; storage path is a
  local JSON file

## Known gaps

- No `--since`/`--until` date filtering on `list`/`export`
- CE requirement default is 20.0, adjustable only via `--requirement`
- No edit/delete of existing entries (append-only log)
- Negative hours/credits are accepted without validation
- No man page or shell completion
