# Korea Statutory Compliance Mini-Tools (Open Source — MIT)

Lightweight, dependency-free Python utilities implementing South Korean statutory formulas and validation rules in English.

Maintained by [Anyeong Soft](https://en.anyeong-soft.com/), a custom software development company in Incheon, South Korea.

## Included Tools
1. **`severance_calc.py`** — South Korea statutory severance pay (`퇴직금`) calculator following Ministry of Employment and Labor (MOEL) rules (3-month Average Wage, 3/12 bonus & prior-year annual leave proration, Ordinary Wage floor).
2. **`mfds_udi_parser.py`** — GS1 UDI string parser & GTIN-14 check-digit validator for South Korea MFDS IMDIS medical device reporting (`(01)` GTIN, `(17)` Expiry, `(10)` Lot, `(21)` Serial).
3. **`etax_penalty_calc.py`** — South Korea e-Tax Invoice (`전자세금계산서`) late-issuance, non-issuance, and late-transmission VAT penalty estimator.

## Quick Start
```bash
python3 severance_calc.py
python3 mfds_udi_parser.py
python3 etax_penalty_calc.py
```

## Scope and Limits
These are simplified estimators for a first check. They are not legal or tax advice; confirm the result against the current statute or with a licensed Korean labor attorney or tax accountant.
- `severance_calc.py` checks only the one-year service condition. It does not check the 15-hours-per-week condition and does not handle excluded periods, interim settlements, or retirement pension plans.
- `mfds_udi_parser.py` reads the human-readable form with parenthesised application identifiers, not raw scanner output with FNC1 separators.
- `etax_penalty_calc.py` applies a flat rate to the supply value for one violation at a time. Caps and overlapping penalties are not handled.

## Custom Korean ERP / WMS / OCR Integration
Anyeong Soft builds custom bilingual Korean ERP, barcode WMS, and document automation systems.
Price ranges from 79 past quotes are published here: https://en.anyeong-soft.com/cost-explorer

## License
MIT License — free for commercial and internal HR/finance/engineering use.
