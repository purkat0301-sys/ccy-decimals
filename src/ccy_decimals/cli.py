"""Command line for ccy-decimals."""
from __future__ import annotations

import argparse
import csv
import io
import json
import sys
from pathlib import Path

from . import __version__
from .check import Result, check

AMT_ALIASES = ("amount", "amt", "value", "total", "price", "gross")
CCY_ALIASES = ("currency", "ccy", "curr", "iso_currency", "currency_code")


def _open(path: Path) -> io.StringIO:
    data = path.read_bytes()
    if data.startswith((b"\xff\xfe", b"\xfe\xff")):
        return io.StringIO(data.decode("utf-16"))
    return io.StringIO(data.decode("utf-8-sig"))


def _col(headers: list[str], aliases: tuple[str, ...], explicit: str | None) -> str | None:
    lower = {h.lower().strip().replace(" ", "_"): h for h in headers}
    if explicit:
        key = explicit.lower().replace(" ", "_")
        return lower.get(key) if explicit not in headers else explicit
    for a in aliases:
        if a in lower:
            return lower[a]
    return None


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        prog="ccy-decimals",
        description="Check that amounts use no more decimal places than the ISO 4217 minor unit of their currency.",
    )
    p.add_argument("--version", action="version", version=f"ccy-decimals {__version__}")
    sub = p.add_subparsers(dest="cmd", required=True)
    t = sub.add_parser("one", help="check one amount and currency")
    t.add_argument("amount")
    t.add_argument("currency")
    t.add_argument("--format", choices=("text", "json"), default="text")
    s = sub.add_parser("csv", help="check amount and currency columns")
    s.add_argument("file")
    s.add_argument("--amount-col", help="amount column (default: amount, value, total, price)")
    s.add_argument("--currency-col", help="currency column (default: currency, ccy)")
    s.add_argument("--format", choices=("text", "json"), default="text")
    a = p.parse_args(argv)
    if a.cmd == "one":
        r = check(a.amount, a.currency)
        if a.format == "json":
            json.dump(r.__dict__, sys.stdout, indent=2)
            sys.stdout.write("\n")
        else:
            extra = f" ({r.decimals}/{r.allowed})" if r.reason == "too-many-decimals" else ""
            print(f"{a.currency} {a.amount}: {'ok' if r.ok else r.reason}{extra}")
        return 0 if r.ok else 1
    path = Path(a.file)
    try:
        with _open(path) as fh:
            reader = csv.DictReader(fh)
            if not reader.fieldnames:
                raise ValueError(f"{path}: no header row")
            headers = list(reader.fieldnames)
            c_amt = _col(headers, AMT_ALIASES, a.amount_col)
            c_ccy = _col(headers, CCY_ALIASES, a.currency_col)
            if c_amt is None or c_ccy is None:
                raise ValueError(f"{path}: need amount and currency columns")
            rows: list[Result] = []
            locs: list[str] = []
            for n, rec in enumerate(reader, start=1):
                rows.append(check(rec.get(c_amt) or "", rec.get(c_ccy) or ""))
                locs.append(f"row {n}")
    except (OSError, ValueError, UnicodeDecodeError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    bad = [r for r in rows if not r.ok]
    if a.format == "json":
        json.dump(
            {"rows": len(rows), "ok": len(rows) - len(bad), "errors": len(bad), "results": [r.__dict__ for r in rows]},
            sys.stdout,
            indent=2,
        )
        sys.stdout.write("\n")
    else:
        print(f"{len(rows)} amount(s): {len(rows) - len(bad)} ok, {len(bad)} error(s)")
        for loc, r in zip(locs, rows):
            if not r.ok:
                extra = f" ({r.decimals} written, {r.allowed} allowed)" if r.reason == "too-many-decimals" else ""
                print(f"{loc}: {r.currency} {r.raw_amount}: {r.reason}{extra}")
    return 1 if bad else 0
