# Task 1: Data Cleaning & Preprocessing

## Objective
Clean a raw customer dataset containing missing values, duplicates, and inconsistent
formatting, and produce an analysis-ready dataset.

## Files in this repo
| File | Description |
|---|---|
| `raw_customer_data.csv` | Original raw dataset (messy) |
| `clean_data.py` | Python/Pandas script that performs all cleaning steps |
| `cleaned_customer_data.csv` | Final cleaned output |
| `cleaning_summary.txt` | Auto-generated before/after summary |
| `README.md` | This file |

## Tools Used
Python 3, Pandas, NumPy

## Steps Performed
1. **Loaded raw data** with `pd.read_csv()`.
2. **Cleaned column headers** — lowercase, stripped spaces, underscores instead of spaces
   (e.g. `Customer ID ` → `customer_id`).
3. **Stripped whitespace** from all text fields (e.g. `"  Karan Mehta  "` → `"Karan Mehta"`).
4. **Removed duplicate rows** using `drop_duplicates()` — 3 exact duplicates removed.
5. **Standardized categorical text**:
   - Gender: `M / male / MALE` → `Male`, `F / female / FEMALE` → `Female`
   - Country: `india / IND` → `India`, `usa / U.S.A / United States` → `USA`, `uk / United Kingdom` → `UK`
6. **Standardized date format** — input had 4 different formats
   (`dd/mm/yyyy`, `yyyy-mm-dd`, `mm-dd-yyyy`, `dd-Mon-yyyy`); all converted to `dd-mm-yyyy`.
7. **Outlier / invalid value treatment** — ages below 0 or above 100 (e.g. `-5`, `150`)
   were treated as invalid and set to null, then imputed.
8. **Handled missing values**:
   - Numeric columns (`age`, `annual_income`, `spending_score`) → filled with **median**
     (median is robust to outliers, unlike mean).
   - Categorical columns (`gender`, `country`) → filled with `"Unknown"`.
   - Rows with an unrecoverable date → dropped (only 0 rows in this run).
9. **Fixed data types** — `age`, `annual_income`, `spending_score`, `customer_id` cast to `int`.
10. **Exported** cleaned file + a plain-text summary of every change.

## Results
| Metric | Before | After |
|---|---|---|
| Rows | 63 | 60 |
| Duplicate rows | 3 | 0 |
| Missing values (total) | 48 | 0 |
| Column name format | Mixed case/spaces | lowercase_snake_case |
| Date formats | 4 different formats | 1 unified format (dd-mm-yyyy) |

Full before/after missing-value breakdown is in `cleaning_summary.txt`.

## How to Run
```bash
pip install pandas numpy
python clean_data.py
```

## Key Learnings
- Missing values should be handled based on column type (median for numeric,
  a placeholder like "Unknown" for categorical) rather than blindly dropping rows.
- Duplicate detection should happen **after** standardizing text/whitespace,
  otherwise near-identical rows won't be caught.
- Outlier treatment (e.g. negative or impossible ages) should happen **before**
  imputing missing values, so bad values don't get treated as valid data.
- Always fix data types last, after all string cleaning is done.
