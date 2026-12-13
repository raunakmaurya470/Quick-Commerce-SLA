```python
import math
import sqlite3
import pandas as pd

df = pd.read_csv("orders_clean.csv")
deliv = df[df["status"] == "delivered"].copy()
deliv["late"] = (deliv["delivery_minutes"] > 10).astype(int)
deliv["hour"] = pd.to_datetime(deliv["order_ts"]).dt.hour
deliv["is_evening"] = deliv["hour"].between(19, 21)
deliv["week"] = pd.to_datetime(deliv["order_ts"]).dt.strftime("%W").astype(int) - 43

# A2: Boundary Check
comp_le = (deliv["delivery_minutes"] <= 10).mean() * 100
comp_lt = (deliv["delivery_minutes"] < 10).mean() * 100
exact_10 = (deliv["delivery_minutes"] == 10.0).sum()
print(f"=== A2 BOUNDARY ===\n<=10: {comp_le:.2f}% | <10: {comp_lt:.2f}% | exact 10.0: {exact_10}\n")

# A3: Baseline
print("=== A3 BASELINE ===")
print(f"Overall: {len(deliv)} delivered | {(1 - deliv['late'].mean())*100:.2f}%")
for city, grp in deliv.groupby("city"):
    print(f"  {city}: {len(grp)} delivered | {(1 - grp['late'].mean())*100:.2f}%")
for w, grp in deliv.groupby("week"):
    print(f"  Week {w}: {len(grp)} delivered | {(1 - grp['late'].mean())*100:.2f}%")

# B3: Categories
print("\n=== B3 CATEGORIES ===")
cat_tbl = deliv.groupby("category").agg(
    orders=("order_id", "count"),
    late_orders=("late", "sum"),
    compliance_pct=("late", lambda s: round((1 - s.mean()) * 100, 2))
).sort_values("compliance_pct")
print(cat_tbl.to_string())

# B4: Top 3 Bottlenecks (Excess Late Orders)
overall_late_rate = deliv["late"].mean()
def map_dp(h):
    if 7 <= h <= 10: return "Morning (07-10)"
    if 11 <= h <= 14: return "Midday (11-14)"
    if 15 <= h <= 18: return "Afternoon (15-18)"
    if 19 <= h <= 21: return "Evening (19-21)"
    return "Night (22-23)"

deliv["day_part"] = deliv["hour"].map(map_dp)
deliv["city_cat"] = deliv["city"] + " x " + deliv["category"]
print(f"\n=== B4 EXCESS LATE ORDERS (Overall late rate: {overall_late_rate:.4%}) ===")
for label, col in [("Day-Part", "day_part"), ("Cluster", "cluster"), ("City x Category", "city_cat")]:
    g = deliv.groupby(col).agg(orders=("order_id", "count"), late_orders=("late", "sum"))
    g["compliance_pct"] = round((1 - g["late_orders"] / g["orders"]) * 100, 2)
    g["excess_late"] = round(g["late_orders"] - g["orders"] * overall_late_rate, 1)
    print(f"Top {label}:")
    print(g.sort_values("excess_late", ascending=False).head(1).to_string())

# B5: 95% Confidence Intervals
def ci_gap(seg_df, comp_df, label):
    m1, s1, n1 = seg_df["delivery_minutes"].mean(), seg_df["delivery_minutes"].std(ddof=1), len(seg_df)
    m2, s2, n2 = comp_df["delivery_minutes"].mean(), comp_df["delivery_minutes"].std(ddof=1), len(comp_df)
    gap = m1 - m2
    se = math.sqrt(s1**2 / n1 + s2**2 / n2)
    lo, hi = gap - 1.96 * se, gap + 1.96 * se
    print(f"{label}: gap={gap:+.2f} min, 95% CI=[{lo:.2f}, {hi:.2f}], includes_zero={lo <= 0 <= hi}")

print("\n=== B5 CONFIDENCE INTERVALS ===")
ci_gap(deliv[deliv["day_part"] == "Evening (19-21)"], deliv[deliv["day_part"] != "Evening (19-21)"], "Evening vs Other Day-Parts")
ci_gap(deliv[deliv["cluster"] == "Whitefield"], deliv[deliv["cluster"] != "Whitefield"], "Whitefield vs Other Clusters")
ci_gap(deliv[(deliv["city"] == "Mumbai") & (deliv["category"] == "Fruits & Vegetables")],
       deliv[(deliv["city"] == "Mumbai") & (deliv["category"] != "Fruits & Vegetables")], "Mumbai F&V vs Other Mumbai Cats")
ci_gap(deliv[deliv["category"] == "Ice Cream & Frozen"], deliv[deliv["category"] == "Grocery & Staples"], "Ice Cream vs Grocery (All Hours)")
ci_gap(deliv[(deliv["category"] == "Ice Cream & Frozen") & (~deliv["is_evening"])],
       deliv[(deliv["category"] == "Grocery & Staples") & (~deliv["is_evening"])], "Ice Cream vs Grocery (Outside Evening)")

# E3 (X3): Weekly Evening Trend
print("\n=== E3 (X3) WEEKLY EVENING TREND ===")
for w, grp in deliv.groupby("week"):
    ev = grp[grp["is_evening"]]
    non_ev = grp[~grp["is_evening"]]
    print(f"Week {w}: Evening Share={len(ev)/len(grp)*100:.2f}% | Evening Comp={(1-ev['late'].mean())*100:.2f}% | Non-Evening Comp={(1-non_ev['late'].mean())*100:.2f}%")
```[cite: 4]
