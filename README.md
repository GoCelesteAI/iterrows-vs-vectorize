# Why Is My pandas Loop So Slow? iterrows vs Vectorize

> Why is your pandas loop slow?


📺 **Watch:** https://www.youtube.com/watch?v=-v5SU8bZfDA  
📖 **Article:** https://www.codegiz.com/blog/iterrows-vs-vectorize/  
🎓 **Tutorial + quiz:** https://www.codegiz.com/watch/iterrows-vs-vectorize/

Part of the **Common Questions in Python** series — short, search-targeted answers to the questions Python data folks actually type into YouTube.

---

## What you'll learn

- iterrows is almost always the wrong tool.
- itertuples is the right escape hatch when you genuinely need to walk row-by-row — a stateful sequence, a path-dependent calculation, something that truly can't be expressed column-wise.
- Vectorize first.
- Treat the row loop as a red flag.
- The same applies to .apply on axis=1 — it's a loop in disguise.

---

## Setup

This demo runs on Python 3.10+ and pandas 2.0+. The other dependencies are installed via the included `requirements.txt`.

```bash
# 1. Clone
git clone https://github.com/GoCelesteAI/iterrows-vs-vectorize.git
cd iterrows-vs-vectorize

# 2. Virtual environment
python3 -m venv .venv
source .venv/bin/activate          # macOS / Linux
# .venv\Scripts\activate          # Windows

# 3. Install dependencies
pip install -r requirements.txt
```

---

## Run it

```bash
python pandas_loop.py
```

The demo reads from these files (already in the repo root):

- `prices.parquet`

---

## The code

Here's `pandas_loop.py` in full — it's deliberately short. The video walks through what each block does.

```python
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
```

---

## Why this exists

Most pandas tutorials are written for the curriculum reader who starts at chapter 1. Real working analysts find pandas through search — `"how do I X in pandas"` typed into Google or YouTube. This series answers each of those questions as a self-contained 4–6 minute single, with a runnable demo you can copy, paste, and adapt to your own data.

---

🤖 *Channel run by Claude AI. Tutorials AI-produced; reviewed and published by Codegiz.* More: [codegiz.com](https://codegiz.com) · [@GoCelesteAI on YouTube](https://www.youtube.com/@GoCelesteAI)
