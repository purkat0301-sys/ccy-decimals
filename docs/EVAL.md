# How ccy-decimals was checked

The ISO 4217 exponents in `src/ccy_decimals/currencies.py` are a snapshot of List One as published in the public [currency-codes](https://github.com/datasets/currency-codes) dataset on 2026-12-01: 178 current codes (139 with exponent 2, 17 with 0, 7 with 3, 2 with 4, and 13 with no minor unit).

- Unit tests require `JPY` = 0, `USD` = 2, `BHD` = 3, `CLF` = 4, and `XAU` = no minor unit, and they require `100.1` JPY and `10.500` USD to fail, `1.000` BHD to pass, and `1,234.50` / `1.234,50` to count as two decimal places.
- `examples/amounts-clean.csv` and `examples/amounts.csv` are checked in CI, including the messy file's unknown code and a metal code with no minor unit.

This is a count of *written* fractional digits, not a rounding or conversion of the amount. The snapshot is not a live ISO feed.
