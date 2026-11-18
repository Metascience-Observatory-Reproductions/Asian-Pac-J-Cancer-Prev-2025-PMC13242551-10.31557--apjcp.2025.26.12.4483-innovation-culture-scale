# Reproducing data in "Innovation Culture in Oncology (IC-O) Scale: Psychometric Development and Validation Among Healthcare Professionals at a Comprehensive Cancer Center in Oman" with a random number generator

**Summary**

- **330 published cells are reproduced exactly** by NumPy's legacy generator after
  `np.random.seed(42)`: 150 of the 180 cells of Table 2 (item means, SDs, skewness, kurtosis and
  Cronbach's alpha if item deleted) and all 180 cells of Table 3 (CFA loadings).
- Three short recipes, each starting from `np.random.seed(42)`: a simulated 200 × 30 matrix of
  5-point responses whose column statistics give Table 2's four descriptive columns;
  `np.random.normal(0.86, 0.015, 30)` for the alpha column; and a loop of
  `uniform(0.6, 0.8)` / `uniform(0, 0.15, 5)` per item for Table 3.
- The paper presents the tables as results from 202 healthcare professionals analysed in SPSS.
  It does not say that any value was simulated.
- The matrix that reproduces Table 2's descriptive columns has 200 rows, not 202, and its items
  are uncorrelated: its own Cronbach's alpha is −0.171, against the published 0.831–0.884.
- Table 2's Item-Total Correlation column (30 cells) is not reproduced.

## Paper

Ayaad O., AlHasni N., AlMadhoun E., Al Riyami N., Al Faliti B., Abukoukash K., Ibrahim W.,
Ibrahim R., Al-Awaisi H., AlDhahli S., Elmughrabi E., Alkhoulli L., Ayyad M., Qaddumi B.,
Al-Baimani K. "Innovation Culture in Oncology (IC-O) Scale: Psychometric Development and
Validation Among Healthcare Professionals at a Comprehensive Cancer Center in Oman." *Asian
Pacific Journal of Cancer Prevention* 2025; 26(12): 4483–4492.
[doi:10.31557/APJCP.2025.26.12.4483](https://doi.org/10.31557/APJCP.2025.26.12.4483) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC13242551).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Tables

**Table 2**, "Item-Level Descriptive and Reliability Statistics for the Innovation Culture
Scale", gives six statistics for each of the 30 items. **Table 3**, "Confirmatory Factor
Analysis (CFA) Loadings for Innovation Culture Scale", gives a loading of every item on each of
six factors. Both are transcribed from the article XML into `table2_item_statistics.csv` and
`table3_cfa_loadings.csv` (Table 3's unlabelled item column is named `Item`).

What the paper says about them:

- Methods, Sample: "The study sample included 202 clinical staff members selected through
  convenience sampling."
- Methods, Data analysis: "Data were analyzed using IBM SPSS Statistics version 23, supplemented
  by psychometric analysis tools for scale validation." and "Descriptive statistics, including
  means, standard deviations, skewness, and kurtosis, were calculated to examine the distribution
  and response patterns of each item on the Innovation Culture Scale."
- Results: "Table 2 presents detailed item-level statistics for the 30-item Innovation Culture
  Scale used in healthcare settings." and "the Cronbach's Alpha (if item deleted) values vary
  from 0.831 to 0.884".
- Results: "Table 3 presents standardized factor loadings from a Confirmatory Factor Analysis
  (CFA) of the 30-item Innovation Culture Scale".
- Availability of Data: "The datasets generated and/or analyzed during the current study are
  available from the corresponding author upon reasonable request."

The article contains no mention of simulation, random or synthetic values, or a seed.

## Finding

```python
import numpy as np
from scipy import stats

# Table 2: Mean, Standard Deviation, Skewness, Kurtosis
np.random.seed(42)
X = np.clip(np.round(np.random.normal(3.8, 0.6, (200, 30))), 1, 5)   # 200 respondents x 30 items
mean, sd = X.mean(0), X.std(0, ddof=1)
skew, kurt = stats.skew(X), stats.kurtosis(X)

# Table 2: Cronbach's Alpha (if item deleted)
np.random.seed(42)
alpha = np.random.normal(0.86, 0.015, 30)

# Table 3: loadings; FACTOR = items 1-5, 6-10, 11-15, 16-21, 22-25, 26-30 on factors 1-6
np.random.seed(42)
for i in range(30):
    own = np.random.uniform(0.6, 0.8)
    others = np.random.uniform(0, 0.15, 5)
    loadings[i] = np.insert(others, FACTOR[i], own)
# every value then rounded with np.round: 2 decimals, alpha 3
```

- **Table 2, descriptive columns: 120 of 120 cells.** The responses are normal draws with mean
  3.8 and SD 0.6, rounded to whole points and clipped to 1–5. Mean and SD (with n − 1) are
  reproduced, as are skewness and kurtosis in their uncorrected form (`scipy.stats` defaults).
  The bias-corrected forms that SPSS reports match 27 and 0 of 30 cells.
- **Table 2, Cronbach's Alpha: 30 of 30 cells.** Normal draws, mean 0.86 and SD 0.015, stream
  positions 0–29, at 3 decimals. This is the block the screen reported.
- **Table 3: 180 of 180 cells.** For each item in turn, one `uniform(0.6, 0.8)` draw for the
  factor the item belongs to, then five `uniform(0, 0.15)` draws for the other factors in
  factor order: 6 draws per item, stream positions 0–179.

Run `python replay.py`. It regenerates every claimed cell, writes `compare.csv` and exits
non-zero on any mismatch. It ends with:

    330 of 330 claimed cells reproduced (Table 2: 150 of 180 cells claimed; Table 3: 180 of 180).

## Published vs generated values

Generated values are rounded to the printed decimals with `np.round`; `compare.csv` has every
cell with the unrounded value.

**Table 2**, items 1, 2 and 30:

| Item | | Mean | Standard Deviation | Skewness | Kurtosis | Cronbach's Alpha |
|---|---|---|---|---|---|---|
| Item_1 | published | 3.73 | 0.62 | -0.15 | -0.03 | 0.867 |
| Item_1 | generated | 3.73 | 0.62 | -0.15 | -0.03 | 0.867 |
| Item_2 | published | 3.80 | 0.72 | 0.08 | -0.61 | 0.858 |
| Item_2 | generated | 3.80 | 0.72 | 0.08 | -0.61 | 0.858 |
| Item_30 | published | 3.91 | 0.59 | -0.13 | 0.28 | 0.856 |
| Item_30 | generated | 3.91 | 0.59 | -0.13 | 0.28 | 0.856 |

**Table 3**, items 1, 2 and 30:

| Item | | Factor_1 | Factor_2 | Factor_3 | Factor_4 | Factor_5 | Factor_6 |
|---|---|---|---|---|---|---|---|
| Item_1 | published | 0.67 | 0.14 | 0.11 | 0.09 | 0.02 | 0.02 |
| Item_1 | generated | 0.67 | 0.14 | 0.11 | 0.09 | 0.02 | 0.02 |
| Item_2 | published | 0.61 | 0.13 | 0.09 | 0.11 | 0.00 | 0.15 |
| Item_2 | generated | 0.61 | 0.13 | 0.09 | 0.11 | 0.00 | 0.15 |
| Item_30 | published | 0.03 | 0.10 | 0.06 | 0.14 | 0.02 | 0.73 |
| Item_30 | generated | 0.03 | 0.10 | 0.06 | 0.14 | 0.02 | 0.73 |

## Supporting observations (`python checks.py`)

1. **The simulated matrix has 200 rows; the paper reports 202 participants.** The 16
   demographic percentages in the Results all equal a count out of 202 (for example 34.16% = 69,
   54.46% = 110); only 2 of 16 fit a count out of 200. With 200 rows the recipe reproduces 120
   of 120 descriptive cells; with 198, 199, 201 or 202 rows it reproduces 54, 59, 55 and 62.
2. **The matrix behind the descriptive columns cannot have produced the reliability columns.**
   Its 30 items are independent draws. Its Cronbach's alpha is −0.171, alpha if item deleted
   ranges from −0.243 to −0.102, and corrected item-total correlations range from −0.151 to
   0.132. Table 2 prints 0.831–0.884 and 0.384–0.687 for the same items.
3. **The rounding is NumPy's.** Item means are multiples of 1/200, and 18 of 30 fall exactly on
   a half (x.xx5). `np.round` gives the printed value for all 18. Python's built-in `round()`
   gives it for 1, and rounding exact halves up gives it for 6.
4. **The two reliability columns are unrelated.** Items with a higher item-total correlation
   normally have a lower alpha if deleted. In Table 2 the correlation between the two columns is
   +0.19 (p = 0.30, n = 30). Alpha if item deleted spans 0.053 across 30 items.
5. **Table 3's ends are half-frequency.** Of the 150 cross-loadings, 0.00 and 0.15 each appear
   5 times, while the 14 values between average 10 each. This is the pattern of
   `round(uniform(0, 0.15), 2)`. All 30 own-factor loadings lie between 0.60 and 0.78.
6. **Table 3 assigns item 26 to a different factor from Table 1.** Table 1 lists items 22–26 as
   "Organizational Climate" and 27–30 as "Innovation Success" (5 and 4 items). Table 3 loads
   items 22–25 on Factor_5 and 26–30 on Factor_6 (4 and 5 items).
7. **The text's ranges match the tables.** The Abstract's ranges for all five reproduced
   Table 2 columns equal the columns' minimum and maximum.

## Not explained

- **Item-Total Correlation (Table 2, 30 cells).** Values 0.384–0.687 at 3 decimals. The screen
  found no generator for this column (`screen/table2_item_statistics.csv.*.json`). `checks.py`
  (item 9) also fits 30 consecutive uniform or normal draws, at every offset from 0 to 1,999
  after `np.random.seed(42)` and after each of the three recipes; the best fit misses by 0.10,
  against 0.0005 needed. The column could come from another seed or generator, from a
  calculation on data not reproduced here, or from the study's data.
- **Why three reseeds.** Each recipe starts at stream position 0; whether they come from one
  script or several cannot be told from the tables.
- **Table 4 and Figure 1.** The CFA fit indices (CFI 0.962, TLI 0.957, RMSEA 0.042, SRMR
  0.035, χ²/df 1.87, p 0.062) and the AVE values (0.58–0.64) are single numbers and were not
  tested.

## Open checks

- Whether Table 4, Figure 1 or the pilot alphas follow from the generated matrix or loadings.
- No earlier version (thesis, preprint or conference paper) of this study was found.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why
  the values entered the paper.

`sources/` (not committed) holds the article XML and PDF for local reference.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents
as data or results exactly from a standard random-number generator with a well-known seed. The
scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used
that language), so you do not need to trust any detection tool: run them and compare the output
with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does not
reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is still
unexplained.

## Technical notes

- The stream is NumPy's legacy `RandomState`; `np.random.normal` uses the polar method.
- Table 2's alpha column and the first row of the simulated matrix use the same 30 normal draws
  (alpha = 0.86 + 0.015 z, row 1 = round(3.8 + 0.6 z)); `checks.py` item 5 shows the
  correlation is 1.
- Clipping matters: 17 of the 6,000 draws round above 5 and are clipped to 5; none fall below
  1. The matrix holds only 2s (93), 3s (1,774), 4s (3,409) and 5s (724).
- Table 3 interleaves its draws (one own-factor draw, then five cross-loadings, per item). The
  screen tests columns and whole tables, so it did not find this table
  (`screen/table3_cfa_loadings.csv.*.json`).
- `replay.py` counts a cell as reproduced when |published − generated| ≤ half a printed step;
  the 18 means that fall exactly on a half also equal `np.round`'s result.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 2, column 'Cronbach’s Alpha' | `np.random.seed(42)`, then `np.random.normal(0.86, 0.015, 30)` | — | 0–29 | 30 of 30 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `table2_item_statistics.csv` | Table 2 as published (30 items, 6 statistics) |
| `table3_cfa_loadings.csv` | Table 3 as published (30 items, 6 factors) |
| `replay.py` | regenerates both tables with NumPy and writes `compare.csv` |
| `compare.csv` | every published cell with the generated value and the difference |
| `checks.py` | the supporting observations above |
| `screen/` | `rngdetect screen` output for the two transcribed tables |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding Statement). "This research received no specific grant from any funding agency in the public, commercial, or not-for-profit sectors. The study was conducted as part of the authors’ institutional quality and innovation initiatives at Sultan Qaboos Comprehensive Cancer Center (SQCCC), University Medical City, Muscat, Oman."
