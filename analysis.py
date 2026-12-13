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
