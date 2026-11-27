from datetime import date

import json

import nurse_log


def test_parse_date():
    assert nurse_log.parse_date("2026-01-15") == date(2026, 1, 15)


def test_parse_date_rejects_bad_format():
    try:
        nurse_log.parse_date("01/15/2026")
    except ValueError:
        return
    raise AssertionError("expected ValueError for bad date format")


def test_shift_hours_sum():
    log = {
        "shifts": [
            {"date": "2026-01-01", "hours": 8.0},
            {"date": "2026-01-02", "hours": 12.5},
        ],
        "ce": [],
    }
    total = sum(shift["hours"] for shift in log["shifts"])
    assert total == 20.5


def test_ce_gap_when_short():
    ce = [{"credits": 5.0}, {"credits": 8.0}]
    requirement = 20.0
    gap = max(0.0, requirement - sum(c["credits"] for c in ce))
    assert gap == 7.0


def test_ce_gap_zero_when_requirement_met():
    ce = [{"credits": 25.0}]
    requirement = 20.0
    gap = max(0.0, requirement - sum(c["credits"] for c in ce))
    assert gap == 0.0


def test_entries_sort_by_date():
    ce = [
        {"date": "2026-03-01", "credits": 1.0},
        {"date": "2026-01-01", "credits": 1.0},
        {"date": "2026-02-01", "credits": 1.0},
    ]
    ordered = sorted(ce, key=lambda entry: entry["date"])
    assert [entry["date"] for entry in ordered] == ["2026-01-01", "2026-02-01", "2026-03-01"]


def test_cli_add_shift_and_totals(tmp_path, capsys):
    storage = str(tmp_path / "log.json")
    nurse_log.main(["--storage", storage, "add-shift", "2026-01-10", "12"])
    nurse_log.main(["--storage", storage, "add-ce", "2026-01-11", "4", "ACME CE"])
    nurse_log.main(["--storage", storage, "totals", "--requirement", "20"])
    out = capsys.readouterr().out
    assert "Total shift hours: 12.0" in out
    assert "Total CE credits: 4.0" in out
    assert "CE credits still needed: 16.0" in out
    data = json.loads(open(storage, encoding="utf-8").read())
    assert len(data["shifts"]) == 1
    assert data["shifts"][0]["hours"] == 12.0
    assert len(data["ce"]) == 1
