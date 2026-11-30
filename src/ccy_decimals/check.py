"""Count written decimal places against the ISO 4217 minor unit."""
from __future__ import annotations

import re
from dataclasses import dataclass

from .currencies import KNOWN, minor_units


@dataclass(frozen=True)
class Result:
    raw_amount: str
    currency: str
    ok: bool
    reason: str  # ok, empty, unknown-currency, no-minor-unit, bad-amount, too-many-decimals
    decimals: int | None = None
    allowed: int | None = None


_CUR_PREFIX = re.compile(r"^(?:[€$£¥₹₩]|[A-Z]{3}\s+)", re.A)
_CUR_SUFFIX = re.compile(r"(?:\s+[A-Z]{3}|[€$£¥₹₩])$", re.A)


def _strip_currency(amount: str) -> str:
    s = amount.strip()
    s = _CUR_PREFIX.sub("", s)
    s = _CUR_SUFFIX.sub("", s)
    return s.strip()


def _whole_ok(whole: str) -> bool:
    body = whole.replace("-", "").lstrip("+")
    return body.isdigit() or body == ""


def _thousands_groups(parts: list[str]) -> bool:
    if len(parts) < 2:
        return False
    if not _whole_ok(parts[0]):
        return False
    left = parts[0].replace("-", "").lstrip("+")
    if not (1 <= len(left) <= 3):
        return False
    return all(p.isdigit() and len(p) == 3 for p in parts[1:])


def decimal_places(amount: str) -> int:
    """Number of digits written after the decimal separator, or 0 if none."""
    s = _strip_currency(amount).replace(" ", "").replace("'", "")
    if s == "":
        raise ValueError("empty amount")
    # Both separators: the last one is the decimal, the other is thousands.
    if "." in s and "," in s:
        sep = "." if s.rfind(".") > s.rfind(",") else ","
        frac = s.rsplit(sep, 1)[1]
        if not frac.isdigit():
            raise ValueError(f"not a number: {amount!r}")
        return len(frac)
    # Dots only. A single dot is the decimal (so 10.500 is three places, not thousands).
    # Several groups of three (1.234.567) are thousands.
    if "." in s:
        parts = s.split(".")
        if len(parts) > 2 and _thousands_groups(parts):
            return 0
        if len(parts) == 2 and _whole_ok(parts[0]) and parts[1].isdigit():
            return len(parts[1])
        raise ValueError(f"not a number: {amount!r}")
    # Commas only. 1,234 or 1,234,567 are thousands; 1,50 or 1,2345 are decimal.
    if "," in s:
        parts = s.split(",")
        if _thousands_groups(parts):
            return 0
        if len(parts) == 2 and _whole_ok(parts[0]) and parts[1].isdigit():
            return len(parts[1])
        raise ValueError(f"not a number: {amount!r}")
    body = s.replace("-", "").lstrip("+")
    if not body.isdigit():
        raise ValueError(f"not a number: {amount!r}")
    return 0


def check(amount: str, currency: str) -> Result:
    raw = amount
    ccy = (currency or "").strip().upper()
    if (amount or "").strip() == "":
        return Result(raw, ccy, False, "empty")
    if not re.fullmatch(r"[A-Z]{3}", ccy):
        return Result(raw, ccy, False, "unknown-currency")
    if ccy not in KNOWN:
        return Result(raw, ccy, False, "unknown-currency")
    allowed = minor_units(ccy)
    try:
        places = decimal_places(amount)
    except ValueError:
        return Result(raw, ccy, False, "bad-amount")
    if allowed is None:
        return Result(raw, ccy, False, "no-minor-unit", places, None)
    if places > allowed:
        return Result(raw, ccy, False, "too-many-decimals", places, allowed)
    return Result(raw, ccy, True, "ok", places, allowed)
