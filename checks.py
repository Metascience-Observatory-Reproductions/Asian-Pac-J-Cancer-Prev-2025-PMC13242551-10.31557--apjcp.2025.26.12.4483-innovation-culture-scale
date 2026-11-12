"""Consistency checks for Ayaad et al. (2025), Tables 2 and 3. Run: python checks.py

Each numbered block prints the numbers the README quotes.
"""
import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
t2 = list(csv.DictReader(open(HERE / "table2_item_statistics.csv", encoding="utf-8")))
t3 = list(csv.DictReader(open(HERE / "table3_cfa_loadings.csv", encoding="utf-8")))
col = lambda name: np.array([float(r[name]) for r in t2])
MEAN, SD, SKEW, KURT = col("Mean"), col("Standard Deviation"), col("Skewness"), col("Kurtosis")
ALPHA, ITC = col("Cronbach’s Alpha"), col("Item-Total Correlation")
L = np.array([[float(r[f"Factor_{k}"]) for k in range(1, 7)] for r in t3])
FACTOR = [0] * 5 + [1] * 5 + [2] * 5 + [3] * 6 + [4] * 4 + [5] * 5
own = np.array([L[i, FACTOR[i]] for i in range(30)])
cross = np.array([L[i, j] for i in range(30) for j in range(6) if j != FACTOR[i]])

print("1. Ranges stated in the Abstract and Results, against the tables")
for name, v, said in (("Mean", MEAN, "3.68 to 3.91"), ("Standard Deviation", SD, "0.59-0.72"),
                      ("Skewness", SKEW, "-0.28 to +0.18"), ("Kurtosis", KURT, "-0.66 to +0.28"),
                      ("Cronbach's Alpha", ALPHA, "0.831 to 0.884"),
                      ("Item-Total Correlation", ITC, "all exceed 0.30")):
    print(f"   {name}: table {v.min():g} to {v.max():g}; text says {said}")
print(f"   Table 3 own-factor loadings: {own.min():.2f} to {own.max():.2f}; Abstract says loadings (>0.60)")

print("\n2. The simulated response matrix behind Table 2's descriptive columns")
np.random.seed(42)
raw = np.random.normal(3.8, 0.6, (200, 30))
X = np.clip(np.round(raw), 1, 5)
vals, counts = np.unique(X, return_counts=True)
for n in (198, 199, 200, 201, 202):
    np.random.seed(42)
    Xn = np.clip(np.round(np.random.normal(3.8, 0.6, (n, 30))), 1, 5)
    hit = sum(int(np.sum(np.round(v, 2) == p)) for v, p in (
        (Xn.mean(0), MEAN), (Xn.std(0, ddof=1), SD), (stats.skew(Xn), SKEW), (stats.kurtosis(Xn), KURT)))
    print(f"   with {n} rows: {hit} of 120 descriptive cells reproduced")
print(f"   rows (respondents): {X.shape[0]}; the paper reports 202 participants")
print("   response counts: " + ", ".join(f"{int(a)}: {c}" for a, c in zip(vals, counts)))
print(f"   draws rounded above 5 and clipped to 5: {(np.round(raw) > 5).sum()}; below 1: {(np.round(raw) < 1).sum()}")
k = X.sum(axis=0)
ties = int((k % 2 == 1).sum())
tie_ok = int(sum(np.round(k[i] / 200, 2) == MEAN[i] for i in range(30) if k[i] % 2 == 1))
half_up = int(sum(((k[i] + 1) // 2) / 100 == MEAN[i] for i in range(30) if k[i] % 2 == 1))
py_round = int(sum(round(float(k[i]) / 200, 2) == MEAN[i] for i in range(30) if k[i] % 2 == 1))
print(f"   item means are multiples of 1/200; {ties} of 30 fall exactly on a rounding half "
      f"(x.xx5). np.round gives the printed value for {tie_ok} of them, Python's built-in "
      f"round() for {py_round}, and rounding exact halves up for {half_up}")
print(f"   SD with n-1: {int(sum(np.round(X.std(0, ddof=1), 2) == SD))} of 30 match; with n: "
      f"{int(sum(np.round(X.std(0), 2) == SD))} of 30")
print(f"   skewness, scipy default (biased): {int(sum(np.round(stats.skew(X), 2) == SKEW))} of 30; "
      f"bias-corrected (SPSS/pandas): {int(sum(np.round(stats.skew(X, bias=False), 2) == SKEW))} of 30")
print(f"   kurtosis, scipy default (biased): {int(sum(np.round(stats.kurtosis(X), 2) == KURT))} of 30; "
      f"bias-corrected (SPSS/pandas): {int(sum(np.round(stats.kurtosis(X, bias=False), 2) == KURT))} of 30")


def cronbach(M):
    kk = M.shape[1]
    return kk / (kk - 1) * (1 - M.var(0, ddof=1).sum() / M.sum(1).var(ddof=1))


a_all = cronbach(X)
a_del = np.array([cronbach(np.delete(X, i, axis=1)) for i in range(30)])
itc_x = np.array([np.corrcoef(X[:, i], X.sum(1) - X[:, i])[0, 1] for i in range(30)])
print("\n3. Reliability of that same matrix (its items are independent draws)")
print(f"   Cronbach's alpha, all 30 items: {a_all:.3f}")
print(f"   alpha if item deleted: {a_del.min():.3f} to {a_del.max():.3f} (published column: {ALPHA.min():.3f} to {ALPHA.max():.3f})")
print(f"   corrected item-total correlations: {itc_x.min():.3f} to {itc_x.max():.3f} (published column: {ITC.min():.3f} to {ITC.max():.3f})")

print("\n4. The two reliability columns of Table 2 against each other")
r, p = stats.pearsonr(ALPHA, ITC)
print(f"   Pearson r(alpha if item deleted, item-total correlation) = {r:+.2f} (p = {p:.2f}, n = 30)")
print(f"   spread of alpha if item deleted: {ALPHA.max() - ALPHA.min():.3f}")

print("\n5. Table 2's alpha column and the first simulated respondent use the same 30 draws")
np.random.seed(42)
z = np.random.standard_normal(30)
print(f"   alpha = 0.86 + 0.015 z and row 1 = round(3.8 + 0.6 z) for the same z: "
      f"r(alpha, unrounded row 1) = {np.corrcoef(0.86 + 0.015 * z, raw[0])[0, 1]:.6f}")

print("\n6. Table 3 rounding pattern")
cv, cc = np.unique(np.round(cross, 2), return_counts=True)
print("   cross-loading counts: " + ", ".join(f"{a:.2f}: {c}" for a, c in zip(cv, cc)))
print(f"   0.00 and 0.15 each appear {cc[0]} and {cc[-1]} times; interior values average "
      f"{cc[1:-1].mean():.1f} (round(uniform(0, 0.15), 2) gives the end values half the width)")
print(f"   all {cross.size} cross-loadings are between 0 and 0.15 and all 30 own loadings are "
      f"between {own.min():.2f} and {own.max():.2f}")

print("\n7. Item-to-factor assignment, Table 1 domains against Table 3 loadings")
t1 = [0] * 5 + [1] * 5 + [2] * 5 + [3] * 6 + [4] * 5 + [5] * 4   # Table 1: 5, 5, 5, 6, 5, 4 items
diff = [i + 1 for i in range(30) if t1[i] != FACTOR[i]]
print("   items per factor, Table 1: " + str([t1.count(f) for f in range(6)])
      + "; Table 3: " + str([FACTOR.count(f) for f in range(6)]))
print(f"   items placed differently: {diff} (Table 1 'Organizational Climate', Table 3 Factor_6)")

print("\n8. Demographic percentages in the Results, as counts out of 202")
pct = {"aged 20-29": 34.16, "aged 30-39": 27.23, "female": 54.46, "male": 45.54, "0-5 years": 39.60,
       "6-10 years": 33.66, "nurses": 49.50, "physicians": 17.33, "pharmacy": 9.90, "laboratory": 8.42,
       "radiology": 7.43, "bachelor's": 49.50, "master's": 34.65, "diploma": 14.85, "single": 54.46,
       "married": 43.56}
fits = {k: round(v * 202 / 100) for k, v in pct.items()}
ok = sum(round(100 * c / 202, 2) == pct[k] for k, c in fits.items())
print(f"   {ok} of {len(pct)} percentages equal k/202 to 2 decimals: "
      + ", ".join(f"{k} {c}" for k, c in fits.items()))
ok200 = sum(any(round(100 * c / 200, 2) == v for c in range(201)) for v in pct.values())
print(f"   with n = 200: {ok200} of {len(pct)}")

print("\n9. Search for the Item-Total Correlation column in the seed-42 stream")


def best(stream):
    out = 1.0
    for o in range(0, len(stream) - 30):
        x = stream[o:o + 30]
        A = np.c_[np.ones(30), x]
        c = np.linalg.lstsq(A, ITC, rcond=None)[0]
        out = min(out, np.abs(ITC - A @ c).max())
    return out


starts = {"np.random.seed(42)": lambda: None,
          "after recipe A (200x30 normals)": lambda: np.random.normal(size=(200, 30)),
          "after recipe B (30 normals)": lambda: np.random.normal(size=30),
          "after recipe C (180 uniforms)": lambda: np.random.uniform(size=180)}
for label, pre in starts.items():
    for kind in ("uniform", "normal"):
        np.random.seed(42)
        pre()
        s = np.random.random_sample(2030) if kind == "uniform" else np.random.standard_normal(2030)
        print(f"   {label}, {kind}, offsets 0-1999: smallest max residual of an affine fit "
              f"{best(s):.4f} (needs <= 0.0005)")
