"""Regenerate Tables 2 and 3 of Ayaad et al. (2025), Asian Pac J Cancer Prev 26(12):4483-4492,
with NumPy's legacy generator and seed 42, and compare every cell with the published value.

Three recipes, each starting from np.random.seed(42):
  A. Table 2, columns Mean, Standard Deviation, Skewness, Kurtosis: statistics of a simulated
     200 x 30 matrix of 5-point responses, np.clip(np.round(np.random.normal(3.8, 0.6, (200, 30))), 1, 5).
  B. Table 2, column Cronbach's Alpha: np.random.normal(0.86, 0.015, 30).
  C. Table 3, all 180 loadings: for each item, one np.random.uniform(0.6, 0.8) for its own factor,
     then np.random.uniform(0, 0.15, 5) for the other five factors.

A cell counts as reproduced when the published value equals the generated value rounded to the
printed number of decimals (|published - generated| <= half a printed step). Table 2's
Item-Total Correlation column is not reproduced (see README, "Not explained"); its cells are
written to compare.csv with an empty `generated`.

Writes compare.csv and exits non-zero on any mismatch among the reproduced cells.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

t2 = list(csv.DictReader(open(HERE / "table2_item_statistics.csv", encoding="utf-8")))
t3 = list(csv.DictReader(open(HERE / "table3_cfa_loadings.csv", encoding="utf-8")))
ITEMS = [r["Item"] for r in t2]

# ---- A. simulated responses behind Table 2's descriptive columns ----------------------------
np.random.seed(42)
X = np.clip(np.round(np.random.normal(3.8, 0.6, (200, 30))), 1, 5)   # 200 respondents x 30 items
m = X.mean(axis=0)
d = X - m
sd = X.std(axis=0, ddof=1)                                           # sample SD (n - 1)
m2 = (d ** 2).mean(axis=0)
skew = (d ** 3).mean(axis=0) / m2 ** 1.5                             # = scipy.stats.skew(X)
kurt = (d ** 4).mean(axis=0) / m2 ** 2 - 3                           # = scipy.stats.kurtosis(X)

# ---- B. Cronbach's alpha (if item deleted) ----------------------------------------------------
np.random.seed(42)
alpha = np.random.normal(0.86, 0.015, 30)

# ---- C. CFA loadings --------------------------------------------------------------------------
FACTOR = [0] * 5 + [1] * 5 + [2] * 5 + [3] * 6 + [4] * 4 + [5] * 5   # item -> own factor (Table 3)
np.random.seed(42)
L = np.zeros((30, 6))
for i in range(30):
    own = np.random.uniform(0.6, 0.8)
    others = np.random.uniform(0, 0.15, 5)
    L[i] = np.insert(others, FACTOR[i], own)

GEN2 = {"Mean": (m, 2), "Standard Deviation": (sd, 2), "Skewness": (skew, 2), "Kurtosis": (kurt, 2),
        "Cronbach’s Alpha": (alpha, 3), "Item-Total Correlation": (None, 3)}
FACTORS = [f"Factor_{k}" for k in range(1, 7)]


def fmt_diff(pub, gen):
    dd = pub - gen
    return "0" if dd == 0 else f"{dd:.2e}"


rows, tally = [], {}
for col, (g, dec) in GEN2.items():
    for i, r in enumerate(t2):
        pub = float(r[col])
        rec = {"table": "Table 2", "item": ITEMS[i], "column": col, "published": r[col]}
        if g is None:
            rec.update(generated="", diff="")
            tally.setdefault(col, [0, 0, 0])[2] += 1
        else:
            gen = float(g[i])
            ok = abs(pub - gen) <= 0.5 * 10 ** -dec + 1e-12
            rec.update(generated=repr(gen), diff=fmt_diff(pub, gen))
            k = tally.setdefault(col, [0, 0, 0])
            k[0] += ok
            k[1] += 1
        rows.append(rec)
for i, r in enumerate(t3):
    for j, col in enumerate(FACTORS):
        pub, gen = float(r[col]), float(L[i, j])
        ok = abs(pub - gen) <= 0.005 + 1e-12
        rows.append({"table": "Table 3", "item": r["Item"], "column": col, "published": r[col],
                     "generated": repr(gen), "diff": fmt_diff(pub, gen)})
        k = tally.setdefault("Table 3 loadings", [0, 0, 0])
        k[0] += ok
        k[1] += 1

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, ["table", "item", "column", "published", "generated", "diff"])
    w.writeheader()
    w.writerows(rows)

ok = n = 0
for col, (k_ok, k_n, k_skip) in tally.items():
    if k_n:
        print(f"{col}: {k_ok} of {k_n} cells reproduced")
    else:
        print(f"{col}: {k_skip} cells not reproduced by any recipe (listed in compare.csv, not counted)")
    ok += k_ok
    n += k_n
print(f"\n{ok} of {n} claimed cells reproduced (Table 2: 150 of 180 cells claimed; Table 3: 180 of 180).")
sys.exit(0 if ok == n else 1)
