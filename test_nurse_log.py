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


def test_load_log_returns_empty_default_when_missing(tmp_path):
    missing = tmp_path / "does_not_exist.json"
    log = nurse_log.load_log(str(missing))
    assert log == {"shifts": [], "ce": []}


def test_total_shift_hours():
    log = {
        "shifts": [
            {"date": "2026-01-01", "hours": 8.0},
            {"date": "2026-01-02", "hours": 12.5},
        ],
        "ce": [],
    }
    assert nurse_log.total_shift_hours(log) == 20.5


def test_total_shift_hours_empty():
    assert nurse_log.total_shift_hours({"shifts": [], "ce": []}) == 0


def test_total_ce_credits():
    log = {
        "shifts": [],
        "ce": [
            {"credits": 5.0},
            {"credits": 8.0},
        ],
    }
    assert nurse_log.total_ce_credits(log) == 13.0


def test_ce_gap_when_short():
    log = {"shifts": [], "ce": [{"credits": 5.0}, {"credits": 8.0}]}
    assert nurse_log.ce_gap(log, 20.0) == 7.0


def test_ce_gap_zero_when_requirement_met():
    log = {"shifts": [], "ce": [{"credits": 25.0}]}
    assert nurse_log.ce_gap(log, 20.0) == 0.0


def test_sorted_shifts_by_date():
    log = {
        "shifts": [
            {"date": "2026-03-01", "hours": 1.0},
            {"date": "2026-01-01", "hours": 1.0},
            {"date": "2026-02-01", "hours": 1.0},
        ],
        "ce": [],
    }
    ordered = nurse_log.sorted_shifts(log)
    assert [s["date"] for s in ordered] == ["2026-01-01", "2026-02-01", "2026-03-01"]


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


def test_cli_list_sorts_by_date(tmp_path, capsys):
    storage = str(tmp_path / "log.json")
    nurse_log.main(["--storage", storage, "add-shift", "2026-01-03", "8"])
    nurse_log.main(["--storage", storage, "add-shift", "2026-01-01", "8"])
    nurse_log.main(["--storage", storage, "add-shift", "2026-01-02", "8"])
    nurse_log.main(["--storage", storage, "list"])
    out = capsys.readouterr().out
    dates = [line.split()[0] for line in out.splitlines() if line.startswith("  2026")]
    assert dates == ["2026-01-01", "2026-01-02", "2026-01-03"]
