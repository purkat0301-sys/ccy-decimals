"""ISO 4217 minor-unit exponents (List One snapshot, 2026-12-01)."""
from __future__ import annotations

# Snapshot of current ISO 4217 alpha codes and their minor-unit exponents,
# taken from List One as published in the public currency-codes dataset
# (https://github.com/datasets/currency-codes) on 2026-12-01. Codes with no
# minor unit (precious metals, units of account, XXX/XTS) map to None.

_ZERO = frozenset(['BIF', 'CLP', 'DJF', 'GNF', 'ISK', 'JPY', 'KMF', 'KRW', 'PYG', 'RWF', 'UGX', 'UYI', 'VND', 'VUV', 'XAF', 'XOF', 'XPF'])
_THREE = frozenset(['BHD', 'IQD', 'JOD', 'KWD', 'LYD', 'OMR', 'TND'])
_FOUR = frozenset(['CLF', 'UYW'])
_NONE = frozenset(['XAG', 'XAU', 'XBA', 'XBB', 'XBC', 'XBD', 'XDR', 'XPD', 'XPT', 'XSU', 'XTS', 'XUA', 'XXX'])
_TWO = frozenset(['AED', 'AFN', 'ALL', 'AMD', 'AOA', 'ARS', 'AUD', 'AWG', 'AZN', 'BAM', 'BBD', 'BDT', 'BMD', 'BND', 'BOB', 'BOV', 'BRL', 'BSD', 'BTN', 'BWP', 'BYN', 'BZD', 'CAD', 'CDF', 'CHE', 'CHF', 'CHW', 'CNY', 'COP', 'COU', 'CRC', 'CUP', 'CVE', 'CZK', 'DKK', 'DOP', 'DZD', 'EGP', 'ERN', 'ETB', 'EUR', 'FJD', 'FKP', 'GBP', 'GEL', 'GHS', 'GIP', 'GMD', 'GTQ', 'GYD', 'HKD', 'HNL', 'HTG', 'HUF', 'IDR', 'ILS', 'INR', 'IRR', 'JMD', 'KES', 'KGS', 'KHR', 'KPW', 'KYD', 'KZT', 'LAK', 'LBP', 'LKR', 'LRD', 'LSL', 'MAD', 'MDL', 'MGA', 'MKD', 'MMK', 'MNT', 'MOP', 'MRU', 'MUR', 'MVR', 'MWK', 'MXN', 'MXV', 'MYR', 'MZN', 'NAD', 'NGN', 'NIO', 'NOK', 'NPR', 'NZD', 'PAB', 'PEN', 'PGK', 'PHP', 'PKR', 'PLN', 'QAR', 'RON', 'RSD', 'RUB', 'SAR', 'SBD', 'SCR', 'SDG', 'SEK', 'SGD', 'SHP', 'SLE', 'SOS', 'SRD', 'SSP', 'STN', 'SVC', 'SYP', 'SZL', 'THB', 'TJS', 'TMT', 'TOP', 'TRY', 'TTD', 'TWD', 'TZS', 'UAH', 'USD', 'USN', 'UYU', 'UZS', 'VED', 'VES', 'WST', 'XAD', 'XCD', 'XCG', 'YER', 'ZAR', 'ZMW', 'ZWG'])

KNOWN: frozenset[str] = _ZERO | _THREE | _FOUR | _NONE | _TWO


def minor_units(code: str) -> int | None:
    """Return the ISO 4217 exponent, or None if the code has no minor unit.

    Raises KeyError if the code is not in the snapshot.
    """
    c = code
    if c in _ZERO:
        return 0
    if c in _TWO:
        return 2
    if c in _THREE:
        return 3
    if c in _FOUR:
        return 4
    if c in _NONE:
        return None
    raise KeyError(code)
