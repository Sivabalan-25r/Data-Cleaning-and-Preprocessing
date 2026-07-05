import pandas as pd
import numpy as np

# ---------- 1. LOAD ----------
df = pd.read_csv("raw_customer_data.csv")
raw_shape = df.shape

# ---------- 2. CLEAN COLUMN HEADERS ----------
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

# ---------- 3. STRIP WHITESPACE FROM TEXT FIELDS ----------
text_cols = df.select_dtypes(include="object").columns
for col in text_cols:
    df[col] = df[col].astype(str).str.strip()
    df[col] = df[col].replace({"nan": np.nan, "None": np.nan})

# ---------- 4. REMOVE DUPLICATE ROWS ----------
before_dupes = len(df)
df = df.drop_duplicates()
dupes_removed = before_dupes - len(df)

# ---------- 5. STANDARDIZE CATEGORICAL TEXT (Gender) ----------
gender_map = {
    "m": "Male", "male": "Male", "f": "Female", "female": "Female"
}
df["gender"] = df["gender"].str.lower().map(gender_map)

# ---------- 6. STANDARDIZE CATEGORICAL TEXT (Country) ----------
country_map = {
    "india": "India", "ind": "India",
    "usa": "USA", "u.s.a": "USA", "united states": "USA",
    "uk": "UK", "united kingdom": "UK"
}
df["country"] = df["country"].str.lower().map(country_map).fillna(df["country"])

# ---------- 7. FIX DATE FORMAT (convert everything to dd-mm-yyyy) ----------
def parse_date(val):
    if pd.isna(val):
        return np.nan
    for fmt in ("%d/%m/%Y", "%Y-%m-%d", "%m-%d-%Y", "%d-%b-%Y"):
        try:
            return pd.to_datetime(val, format=fmt)
        except (ValueError, TypeError):
            continue
    return pd.to_datetime(val, errors="coerce")  # last resort

df["join_date"] = df["join_date"].apply(parse_date)
df["join_date"] = df["join_date"].dt.strftime("%d-%m-%Y")

# ---------- 8. FIX INVALID / OUT-OF-RANGE VALUES (outlier / bad-data treatment) ----------
# Age must be realistic (assume valid human range 0-100); invalid -> NaN
df["age"] = pd.to_numeric(df["age"], errors="coerce")
df.loc[(df["age"] < 0) | (df["age"] > 100), "age"] = np.nan

# ---------- 9. HANDLE MISSING VALUES ----------
missing_before = df.isnull().sum()

df["age"] = df["age"].fillna(df["age"].median())
df["annual_income"] = df["annual_income"].fillna(df["annual_income"].median())
df["spending_score"] = df["spending_score"].fillna(df["spending_score"].median())
df["gender"] = df["gender"].fillna("Unknown")
df["country"] = df["country"].fillna("Unknown")
df = df.dropna(subset=["join_date"])  # drop rows where date truly unrecoverable

missing_after = df.isnull().sum()

# ---------- 10. FIX DATA TYPES ----------
df["age"] = df["age"].astype(int)
df["annual_income"] = df["annual_income"].astype(int)
df["spending_score"] = df["spending_score"].astype(int)
df["customer_id"] = df["customer_id"].astype(int)

# ---------- 11. SAVE CLEANED FILE ----------
df.to_csv("cleaned_customer_data.csv", index=False)

# ---------- 12. SUMMARY REPORT ----------
summary = f"""
DATA CLEANING SUMMARY
======================
Raw shape:      {raw_shape}
Cleaned shape:  {df.shape}
Duplicates removed: {dupes_removed}

Missing values BEFORE cleaning:
{missing_before.to_string()}

Missing values AFTER cleaning:
{missing_after.to_string()}

Columns renamed to: {list(df.columns)}
"""
print(summary)

with open("cleaning_summary.txt", "w") as f:
    f.write(summary)
