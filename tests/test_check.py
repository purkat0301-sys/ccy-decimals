from ccy_decimals.check import check, decimal_places
from ccy_decimals.currencies import minor_units


def test_exponents():
    assert minor_units("JPY") == 0
    assert minor_units("USD") == 2
    assert minor_units("BHD") == 3
    assert minor_units("CLF") == 4
    assert minor_units("XAU") is None


def test_decimal_places():
    assert decimal_places("100") == 0
    assert decimal_places("100.50") == 2
    assert decimal_places("1,234.50") == 2
    assert decimal_places("1.234,50") == 2
    assert decimal_places("1,234") == 0  # thousands
    assert decimal_places("10.500") == 3
    assert decimal_places("EUR 10.50") == 2


def test_ok_and_bad():
    assert check("100", "JPY").ok
    assert check("100.1", "JPY").reason == "too-many-decimals"
    assert check("10.50", "USD").ok
    assert check("10.500", "USD").reason == "too-many-decimals"
    assert check("1.000", "BHD").ok
    assert check("1.0000", "BHD").reason == "too-many-decimals"
    assert check("1.2345", "CLF").ok
    assert check("10", "XXX").reason == "no-minor-unit"
    assert check("10", "ZZZ").reason == "unknown-currency"
    assert check("", "USD").reason == "empty"
    assert check("abc", "USD").reason == "bad-amount"
