import json
from pathlib import Path
from ccy_decimals.cli import main

EX = Path(__file__).resolve().parents[1] / "examples"


def test_one_ok(capsys):
    assert main(["one", "10.50", "USD"]) == 0
    assert "ok" in capsys.readouterr().out


def test_one_bad():
    assert main(["one", "10.1", "JPY"]) == 1


def test_csv_clean():
    assert main(["csv", str(EX / "amounts-clean.csv")]) == 0


def test_csv_messy(capsys):
    assert main(["csv", str(EX / "amounts.csv"), "--format", "json"]) == 1
    data = json.loads(capsys.readouterr().out)
    reasons = {r["reason"] for r in data["results"] if not r["ok"]}
    assert "too-many-decimals" in reasons
    assert "unknown-currency" in reasons


def test_missing():
    assert main(["csv", "/no/amounts.csv"]) == 2
