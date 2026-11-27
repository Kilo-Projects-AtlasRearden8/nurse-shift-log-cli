# Nurse Shift Log CLI

A tiny, local-first command-line tool for registered nurses to log worked
shifts, track hours, and record continuing-education (CE) credits for state
license renewal. Data lives in a single JSON file on your own computer. No
account, no API key, no internet required.

Built by **Asdale Dynamics, LLC** (Indiana) — plain, practical tools for
healthcare workers, educators, and small-business owners.

## Usage

Run with Python 3 (no dependencies to install):

```bash
python3 nurse_log.py add-shift 2026-01-10 12
python3 nurse_log.py add-ce 2026-01-11 4 "ACME CE"
python3 nurse_log.py totals --requirement 20
python3 nurse_log.py list
python3 nurse_log.py export shift_log.csv
```

Commands:

* `add-shift DATE HOURS` — log a worked shift (DATE as YYYY-MM-DD)
* `add-ce DATE CREDITS PROVIDER` — log CE credits earned
* `list` — show all logged shifts and CE entries
* `totals [--requirement N]` — show total hours, total CE credits, and CE
  credits still needed (default requirement: 20)
* `export FILE.csv` — export all entries to CSV for license paperwork
* `--storage PATH` — use a different JSON log file (default:
  `~/.nurse_shift_log.json`)

Example workflow:

```bash
python3 nurse_log.py add-shift 2026-02-01 12
python3 nurse_log.py add-shift 2026-02-03 8
python3 nurse_log.py add-ce 2026-02-05 2 "Indiana Nurses Association"
python3 nurse_log.py add-ce 2026-02-10 6 "CE University"
python3 nurse_log.py totals --requirement 20
python3 nurse_log.py export my_license_log.csv
```

## Storage

Entries are stored in plain JSON at the storage path (default
`~/.nurse_shift_log.json`). You can back it up, move it, or point the tool at
a different file with `--storage`.

## Tests

Run the offline test suite:

```bash
python3 -m pytest -q
```

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.

Credit: built by Asdale Dynamics, LLC (Indiana), publisher of beginner-friendly
AI education and practical local-first tools.
