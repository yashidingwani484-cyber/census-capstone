# Chart Specifications — Tier-2 Launch Shortlist

## Chart 1: Top 10 Tier-2 Shortlist Weighted Score Contributions & Stability Tier
* **Exact Question Answered:** Which ten Tier-2 districts lead the base launch ranking, how much does each weighted criterion (`0.40 * z_growth`, `0.30 * z_literacy`, `0.30 * z_internet`) contribute to each district's composite score, and which six remain safe across all alternative weightings?
* **Chart Type and Rule:** Comparison (the rule: compare a magnitude across categories with bars, and show the parts with stacking). Horizontal stacked bar chart sorted descending by total `score` (`1.9207` at top down to `0.8868` at bottom), with a vertical dashed reference line at Rank 11 (`0.7915`) and a visual badge/tag distinguishing the `6` all-weighting-safe districts (`1225`, `1130`, `1150`, `1146`, `1123`, `1148`) from the `4` borderline districts (`1210`, `1125`, `1142`, `1167`).
* **X-Axis & Y-Axis:**
  * **X-Axis:** Weighted Z-Score Contribution (`0.40 * z_growth`, `0.30 * z_literacy`, `0.30 * z_internet`) and Net Composite Launch `score` (range `-0.40` to `2.10`, showing negative `z_internet` drag for `1210` and `1167`).
  * **Y-Axis:** Shortlisted Tier-2 Districts labeled as `Rank # — District (State, ID)` from Rank 1 `Jainagar (West Bengal, 1225)` to Rank 10 `Ramwada (Punjab, 1167)`.
* **Data Table / Series Plotted (`outputs/part_c_top10.csv` & `outputs/part_c_results.txt`):**
  * Series 1 (`0.40 * z_growth`): `1225: 0.9340`, `1130: 0.9988`, `1150: 0.5874`, `1146: 0.0936`, `1123: 0.5884`, `1148: 0.5979`, `1210: 0.8448`, `1125: 0.7100`, `1142: 0.1188`, `1167: 0.6170`.
  * Series 2 (`0.30 * z_literacy`): `1225: 0.6360`, `1130: 0.4169`, `1150: 0.3398`, `1146: 0.4899`, `1123: 0.1937`, `1148: 0.3803`, `1210: 0.4859`, `1125: 0.3276`, `1142: 0.1369`, `1167: 0.3803`.
  * Series 3 (`0.30 * z_internet`): `1225: 0.3508`, `1130: 0.1689`, `1150: 0.6250`, `1146: 0.8148`, `1123: 0.4457`, `1148: 0.2163`, `1210: -0.2582`, `1125: 0.0147`, `1142: 0.6672`, `1167: -0.1106`.
  * Reference Threshold (`outputs/part_c_results.txt`): `rank_11_score = 0.7915` (`0.0953` below Rank 10 `0.8868`).
* **Baseline:** The x-axis starts at zero and the bars are drawn from zero, so bar length stays proportional to value (lie factor 1). Truncating it would exaggerate small gaps; the 0.0953 gap between rank 10 and rank 11 must look as small as it is.
* **Design & Accessibility Choice:** Hue marks the three criteria (categories). Use a colorblind-safe Okabe-Ito palette (`#0072B2` blue for growth, `#009E73` bluish-green for literacy, `#E69F00` amber for internet) with direct end-of-bar total labels (`1.9207` to `0.8868`) so values do not rely on color alone and negative internet contributions (`-0.2582` in `1210`, `-0.1106` in `1167`) remain clearly visible.
* **Key Takeaway:** Jainagar (`1225`, `1.9207`) leads by `0.3362` points over Rank 2 Jaigarh (`1130`, `1.5845`), while the `6` safe core districts combine positive z-scores on all three criteria, whereas borderline districts `1210` (`-0.8608` `z_internet`) and `1167` (`-0.3687` `z_internet`) sit close to the `0.7915` cut-off and drop out under digital-heavy weights (`overlap_with_base_digital = 7`).

---

## Chart 2: Tier-2 Indicator Correlation Matrix & Redundancy Diagnosis
* **Exact Question Answered:** Which Tier-2 market indicators move together strongly enough (`|r| > 0.70`) to risk double-counting in a launch score, and which indicators provide independent signals across the `107` Tier-2 districts?
* **Chart Type and Rule:** Relationship (the rule: show how two variables move together with a matrix of correlations). Annotated `4 x 4` correlation heatmap with exact Pearson `r` values printed inside every cell and a bold border highlighting the single pair exceeding `|r| > 0.70`.
* **X-Axis & Y-Axis:**
  * **X-Axis:** Tier-2 Candidate Indicators (`growth_pct`, `literacy_pct`, `internet_users_pct`, `per_capita_income_inr`).
  * **Y-Axis:** Tier-2 Candidate Indicators (`growth_pct`, `literacy_pct`, `internet_users_pct`, `per_capita_income_inr`).
* **Data Plotted (`outputs/part_b_correlation.csv` & `outputs/part_b_results.txt`):**
  * `corr_internet_income = 0.8077` (the sole pair above `0.70`: `pairs_above_0_70 = internet_users_pct & per_capita_income_inr`, `pairs_above_0_70_count = 1`)
  * `corr_literacy_internet = 0.4018`
  * `corr_literacy_income = 0.3111`
  * `corr_growth_literacy = 0.1664`
  * `corr_growth_internet = -0.0237`
  * Diagonal self-correlations = `1.0000`
* **Baseline:** The colour scale is centred on zero correlation and runs from -1 to +1, so white means no relationship. Saturation encodes the ordered magnitude of |r|; hue only marks the sign.
* **Design & Accessibility Choice:** Use a diverging blue-white-red palette (`#2166AC` negative to `#F7F7F7` zero to `#B2182B` positive; no rainbow) paired with centered high-contrast numeric labels inside every cell and a double-line callout box on `(internet_users_pct, per_capita_income_inr) = 0.8077` so the redundancy threshold is legible in grayscale.
* **Key Takeaway:** Only `internet_users_pct` and `per_capita_income_inr` exceed the `0.70` correlation threshold (`r = 0.8077`), justifying assigning `0` weight to `per_capita_income_inr` in Part C while retaining `growth_pct` (`r = 0.1664` with literacy, `-0.0237` with internet) and `literacy_pct` (`r = 0.4018` with internet) as distinct scoring criteria.


---

## Chart 3: Mean Population Growth by Tier-2 State
* **Exact Question Answered:** Which states have the fastest-growing Tier-2 districts, and does one state dominate?
* **Chart Type and Rule:** Comparison (the rule: compare one magnitude across a small number of categories with sorted bars). Horizontal bar chart, 12 bars, sorted descending.
* **X-Axis & Y-Axis:** X-axis is mean `growth_pct` of the state's Tier-2 districts, in percent, 2011 to 2021. Y-axis is the state, with the district count printed beside each label.
* **Baseline:** The x-axis starts at zero. A truncated axis would make Tamil Nadu (15.7766) look several times larger than Bihar (9.7468) when it is about 1.6 times larger.
* **Colour:** One hue for all bars, with Tamil Nadu in a darker saturation to mark the top of the ordered magnitude. A colour-blind-friendly single-hue blue; no rainbow.
* **Data Plotted (`outputs/part_b_state_table.csv`):** Tamil Nadu 15.7766 (9 districts), Odisha 13.3074 (9), West Bengal 12.2599 (9), Madhya Pradesh 11.7846 (8), Rajasthan 11.0295 (9), Kerala 10.8830 (9), Punjab 10.7597 (9), Gujarat 10.4663 (9), Uttar Pradesh 9.9677 (9), Karnataka 9.9246 (9), Maharashtra 9.7517 (9), Bihar 9.7468 (9).
* **Key Takeaway:** Tamil Nadu leads growth at 15.7766, 2.4692 points above Odisha (15.7766 - 13.3074 = 2.4692), but Kerala leads internet use, so no state wins on every criterion.

## Dashboard Layout
Use a tiled layout, not floating, so the three charts never overlap and read in order: Chart 3 (state growth) top left, Chart 2 (correlation) top right, Chart 1 (shortlist) full width below. Chart 3 acts as the filter for the others: clicking a state highlights its districts in Chart 1. The reader gets one filter, the weight set (base, growth, literacy, digital), which re-sorts Chart 1 and shows which districts stay in the top ten.
