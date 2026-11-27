# Nurse Shift Log CLI

A tiny, local-first command-line tool for registered nurses to log worked
shifts, track hours, and record continuing-education (CE) credits for state
license renewal. Everything lives in a single JSON file on your own computer.
No account, no API key, no internet required.

Built by **Asdale Dynamics, LLC** (Indiana) — plain, practical tools for
healthcare workers, educators, and small-business owners.

## Who this is for

Registered nurses — hospital, clinic, and per-diem — who need to self-report
worked hours and CE credits when their license comes up for renewal. If you're
tired of juggling a paper notebook, phone notes, and scattered email
certificates, this tool keeps it all in one place and does the adding for you.

## Why this exists

License renewal shouldn't mean hunting through crumpled notebooks two weeks
before the deadline. This CLI is small enough to learn in minutes, stores
nothing in the cloud, and exports a CSV you can hand to your board of nursing
or attach to your renewal paperwork.

## Installation

No dependencies to install — just Python 3.

```bash
# Make it executable (optional but handy)
chmod +x nurse_log.py

# Run it
./nurse_log.py add-shift 2026-01-10 12
```

Or call it directly with Python:

```bash
python3 nurse_log.py add-shift 2026-01-10 12
```

## Usage

Copy-paste these commands to get started:

```bash
python3 nurse_log.py add-shift 2026-01-10 12
python3 nurse_log.py add-ce 2026-01-11 4 "ACME CE"
python3 nurse_log.py totals --requirement 20
python3 nurse_log.py list
python3 nurse_log.py export shift_log.csv
```

### Commands

| Command | What it does |
|---------|--------------|
| `add-shift DATE HOURS` | Log a worked shift (DATE as `YYYY-MM-DD`) |
| `add-ce DATE CREDITS PROVIDER` | Log CE credits earned from a provider or course |
| `list` | Show all logged shifts and CE entries, newest-friendly by date |
| `totals [--requirement N]` | Show total hours, total CE credits, and credits still needed (default requirement: 20) |
| `export FILE.csv` | Export all entries to CSV for license paperwork |
| `--storage PATH` | Use a different JSON log file (default: `~/.nurse_shift_log.json`) |

### Example workflow

```bash
python3 nurse_log.py add-shift 2026-02-01 12
python3 nurse_log.py add-shift 2026-02-03 8
python3 nurse_log.py add-ce 2026-02-05 2 "Indiana Nurses Association"
python3 nurse_log.py add-ce 2026-02-10 6 "CE University"
python3 nurse_log.py totals --requirement 20
python3 nurse_log.py export my_license_log.csv
```

The `totals` output tells you exactly how many CE credits you still need, so
renewal deadlines don't sneak up on you.

## Storage

Entries are stored in plain JSON at the storage path (default
`~/.nurse_shift_log.json`). Here's what the file looks like:

```json
{
  "shifts": [
    {"date": "2026-02-01", "hours": 12},
    {"date": "2026-02-03", "hours": 8}
  ],
  "ce": [
    {"date": "2026-02-05", "credits": 2, "provider": "Indiana Nurses Association"},
    {"date": "2026-02-10", "credits": 6, "provider": "CE University"}
  ]
}
```

You can back it up, move it, or point the tool at a different file with
`--storage`. Nothing ever leaves your computer unless you choose to export or
share it.

## Tests

Run the offline test suite:

```bash
python3 -m pytest -q
```

Tests cover date parsing, hour totals, CE gap math, date ordering, and
end-to-end CLI behavior. No network access required.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.

Credit: built by Asdale Dynamics, LLC (Indiana), publisher of beginner-friendly
AI education and practical local-first tools.
