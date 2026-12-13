import pandas as pd

raw = pd.read_csv("orders_raw.csv")
stores = pd.read_csv("dark_stores.csv")

n_raw = len(raw)
df = raw.drop_duplicates()
n_dups = n_raw - len(df)

df = df[df["customer_id"] != "test_01"].copy()
n_tests = (n_raw - n_dups) - len(df)

df = df.drop(columns=["city"]).merge(stores, on="store_id", how="left")
df.to_csv("orders_clean.csv", index=False)

n_clean = len(df)
n_cancelled = (df["status"] == "cancelled").sum()
n_delivered = (df["status"] == "delivered").sum()

print(f"Raw rows: {n_raw} | Duplicates removed: {n_dups} | Test records removed: {n_tests}")
print(f"Clean rows: {n_clean} | Cancelled: {n_cancelled} | Delivered: {n_delivered}")
```[cite: 6]
