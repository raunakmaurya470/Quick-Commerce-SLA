import pandas as pd

RAW_FILE = "orders_raw.csv"
STORES_FILE = "dark_stores.csv"

def clean(raw_df, stores_df):
    df = raw_df.drop_duplicates()
    df = df[df["customer_id"] != "test_01"].copy()
    return df.drop(columns=["city"]).merge(stores_df, on="store_id", how="left")

def check(raw_df, clean_df):
    dups = len(raw_df) - len(raw_df.drop_duplicates())
    tests = len(raw_df.drop_duplicates()) - len(clean_df)
    canc = (clean_df["status"] == "cancelled").sum()
    deliv = (clean_df["status"] == "delivered").sum()
    print(f"Raw: {len(raw_df)} | Dups: {dups} | Tests: {tests} | Clean: {len(clean_df)} | Cancelled: {canc} | Delivered: {deliv}")

def summarize(clean_df):
    d = clean_df[clean_df["status"] == "delivered"].copy()
    d["on_time"] = d["delivery_minutes"] <= 10
    print(f"Overall Compliance: {d['on_time'].mean()*100:.2f}%")
    for city, grp in d.groupby("city"):
        print(f"  {city}: {grp['on_time'].mean()*100:.2f}% ({len(grp)} delivered)")
    worst = d.groupby("cluster")["on_time"].mean().idxmin()
    worst_val = d.groupby("cluster")["on_time"].mean().min() * 100
    print(f"Worst Cluster: {worst} ({worst_val:.2f}%)")

if __name__ == "__main__":
    raw = pd.read_csv(RAW_FILE)
    stores = pd.read_csv(STORES_FILE)
    cleaned = clean(raw, stores)
    check(raw, cleaned)
    summarize(cleaned)
```[cite: 5]
