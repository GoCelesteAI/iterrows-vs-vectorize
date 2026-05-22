"""pandas_loop.py — compute daily return three ways on 28k rows, with timing.

Daily return = (Close - Open) / Open

Run:
  python pandas_loop.py
"""
import time
import pandas as pd

df = pd.read_parquet("prices.parquet")
print(f"rows: {len(df):>6}")

# Method 1: iterrows — the textbook anti-pattern
t0 = time.perf_counter()
returns = []
for idx, row in df.iterrows():
  returns.append((row["Close"] - row["Open"]) / row["Open"])
df["ret_iterrows"] = returns
t_iter = (time.perf_counter() - t0) * 1000
print(f"iterrows:    {t_iter:>8.1f} ms")

# Method 2: itertuples — same loop, named tuples instead of Series
t0 = time.perf_counter()
returns = []
for row in df.itertuples(index=False):
  returns.append((row.Close - row.Open) / row.Open)
df["ret_itertuples"] = returns
t_tup = (time.perf_counter() - t0) * 1000
print(f"itertuples:  {t_tup:>8.1f} ms   ({t_iter/t_tup:>4.0f}x faster)")

# Method 3: vectorize — operate on whole columns at once
t0 = time.perf_counter()
df["ret_vector"] = (df["Close"] - df["Open"]) / df["Open"]
t_vec = (time.perf_counter() - t0) * 1000
print(f"vectorize:   {t_vec:>8.2f} ms   ({t_iter/t_vec:>4.0f}x faster)")
