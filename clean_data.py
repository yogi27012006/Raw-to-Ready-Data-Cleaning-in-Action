import pandas as pd

# ── 1. Load the messy dataset ──────────────────────────────────────────
df = pd.read_csv("messy_data.csv")
print("ORIGINAL DATA:")
print(df)
print(f"\nShape: {df.shape}")

# ── 2. Standardize column names ────────────────────────────────────────
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# ── 3. Standardize text values ─────────────────────────────────────────
df["name"] = df["name"].str.strip().str.title()
df["department"] = df["department"].str.strip().str.title()

# ── 4. Remove duplicates ───────────────────────────────────────────────
before = len(df)
df = df.drop_duplicates()
print(f"\nDuplicates removed: {before - len(df)}")

# ── 5. Fix salary column (convert text to number) ──────────────────────
salary_map = {"sixty thousand": 60000}
df["salary"] = df["salary"].replace(salary_map)
df["salary"] = pd.to_numeric(df["salary"], errors="coerce")

# ── 6. Fix date column (handle multiple formats) ───────────────────────
df["join_date"] = pd.to_datetime(df["join_date"], dayfirst=False, errors="coerce")

# ── 7. Handle missing values ───────────────────────────────────────────
df["salary"] = df["salary"].fillna(df["salary"].median())
df["age"] = df["age"].fillna(df["age"].median())
df["department"] = df["department"].fillna("Unknown")
df = df.dropna(subset=["name"])   # Drop rows with no name at all

# ── 8. Reset index ─────────────────────────────────────────────────────
df = df.reset_index(drop=True)

print("\nCLEAN DATA:")
print(df)
print(f"\nShape: {df.shape}")

# ── 9. Save outputs ────────────────────────────────────────────────────
df.to_csv("clean_data.csv", index=False)
df.to_excel("clean_data.xlsx", index=False)

print("\nFiles saved: clean_data.csv and clean_data.xlsx")