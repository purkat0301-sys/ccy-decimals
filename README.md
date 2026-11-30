> **Need to catch a yen amount written as `1500.50`, or a US dollar amount with three decimal places, before the file goes to the bank? Start here.**
> ccy-decimals counts the fractional digits written on each amount and compares them with the ISO 4217 minor-unit exponent of that row's currency. It does not convert or round the amount.

<div align="center">

# ccy-decimals

**Does this amount use more decimal places than the currency allows?**

[![CI](https://github.com/purkat0301-sys/ccy-decimals/actions/workflows/ci.yml/badge.svg)](https://github.com/purkat0301-sys/ccy-decimals/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB.svg)](pyproject.toml)
[![Dependencies: 0](https://img.shields.io/badge/dependencies-0-brightgreen.svg)](pyproject.toml)

<img src="docs/csv.svg" alt="ccy-decimals reporting a yen amount with a decimal, a dollar amount with three places, and an unknown currency" width="800">

<sub>Real output on the fictional file in <a href="examples">examples/</a>. Made with <a href="https://github.com/purkat0301-sys/readme-shots">readme-shots</a>.</sub>

</div>

---

## Why

ISO 4217 gives each currency a minor-unit exponent: 0 for JPY and KRW, 2 for EUR and USD, 3 for BHD and KWD, 4 for CLF. A payment file that writes `1500.5` yen or `10.999` dollars will often fail a bank upload, or be stored as the wrong number of cents. ccy-decimals is a local check on that CSV.

## Quick start

```bash
pip install git+https://github.com/purkat0301-sys/ccy-decimals

ccy-decimals one 1500.5 JPY
ccy-decimals csv payments.csv
```

The CSV command looks for `amount` / `value` / `total` / `price` and `currency` / `ccy`. Override with `--amount-col` and `--currency-col`. `1,234.50` and `1.234,50` are both read as two decimal places; `1,234` is read as a thousands grouping (zero decimal places).

## What it checks

| Reason | Meaning |
|---|---|
| `too-many-decimals` | More fractional digits were written than the currency's minor-unit exponent |
| `unknown-currency` | The currency is not a three-letter code in the ISO 4217 List One snapshot (dated 2026-12-01) |
| `no-minor-unit` | The code is in the snapshot but has no minor unit (precious metals, some units of account, `XXX` / `XTS`) |
| `bad-amount` | The amount cell is not a number |
| `empty` | The amount cell is empty |

Fewer decimal places than the exponent (`10` USD, or `10.5` USD) are accepted. Trailing written zeros count (`10.500` USD fails).

Exit codes: `0` all ok, `1` one or more bad rows, `2` usage or read error.

## Use it in CI

```yaml
- run: pip install git+https://github.com/purkat0301-sys/ccy-decimals
- run: ccy-decimals csv payments.csv
```

## Limitations

- The currency list is a dated snapshot, not a live ISO feed. Some payment processors use a different width than ISO 4217 for a few codes (for example ISK); this tool follows the ISO exponent.
- It does not check that the amount is a valid price, only that it is not written more precisely than the currency allows.
- Tested on made-up tables, not on a live payments extract.

## Compared with other options

A GitHub search on 2026-12-01 found ISO 4217 code validators and input widgets, but no dedicated CSV checker for *written decimal places* against the minor-unit exponent. ccy-decimals is that check.

Related: [fx-table-audit](https://github.com/purkat0301-sys/fx-table-audit), [csv-map](https://github.com/purkat0301-sys/csv-map).

## Develop

```bash
python -m pip install -r requirements-dev.txt -e .
python -m pytest
```

Dependencies are pinned in `requirements-dev.txt`, and the workflow actions are pinned to commit SHAs. Plan: [ROADMAP.md](ROADMAP.md). Changes: [CHANGELOG.md](CHANGELOG.md). How it was checked: [docs/EVAL.md](docs/EVAL.md).

## License

MIT, see [LICENSE](LICENSE).
