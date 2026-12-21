# Part C Findings — Tier-2 Launch Shortlist & Weight Sensitivity

## (a) Top 10 Tier-2 Launch Shortlist (Base Weights: 0.40 Growth, 0.30 Literacy, 0.30 Internet)
From `outputs/part_c_top10.csv` and `outputs/part_c_results.txt`, the ten shortlisted Tier-2 districts are:
1. **1225 — Jainagar (West Bengal)**: score `1.9207` (`rank_1_district_id = 1225`, `rank_1_score = 1.9207`)
2. **1130 — Jaigarh (Tamil Nadu)**: score `1.5845` (`rank_2_district_id = 1130`, `rank_2_score = 1.5845`)
3. **1150 — Surnagar (Kerala)**: score `1.5521` (`rank_3_district_id = 1150`, `rank_3_score = 1.5521`)
4. **1146 — Shivgarh (Kerala)**: score `1.3984`
5. **1123 — Devora (Tamil Nadu)**: score `1.2279`
6. **1148 — Devganj (Kerala)**: score `1.1946`
7. **1210 — Bhaur (Odisha)**: score `1.0724`
8. **1125 — Lakpally (Tamil Nadu)**: score `1.0523`
9. **1142 — Laknagar (Kerala)**: score `0.9229`
10. **1167 — Ramwada (Punjab)**: score `0.8868` (`rank_10_district_id = 1167`, `rank_10_score = 0.8868`)

## (b) Stable vs. Borderline Districts & How Each Group Is Used
In `outputs/part_c_results.txt`, `6` districts appear in the Top 10 across the base weights and all three alternative weight sets (`stable_in_all_four_count = 6`, `stable_in_all_four_ids = 1123; 1130; 1146; 1148; 1150; 1225`), with overlaps of `overlap_with_base_growth = 9`, `overlap_with_base_literacy = 9`, and `overlap_with_base_digital = 7`. The remaining `4` base Top 10 districts (`10 - 6 = 4`, namely `1210`, `1125`, `1142`, and `1167`) are borderline because their inclusion depends on the weight set chosen (`digital` overlap is `7`, meaning `3` slots shift under the digital-heavy weights). Leadership should treat the `6` stable districts as anchor launch markets committed upfront, while treating the `4` borderline districts as conditional or wave-2 candidates gated by channel strategy (e.g., prioritizing digital-leaning picks when leaning into digital weights or growth/literacy picks when leaning into growth or literacy weights).

## (c) Gap Between Rank 10 and Rank 11
The score gap between rank 10 and rank 11 is `0.8868 - 0.7915 = 0.0953` (`rank_10_score = 0.8868` vs. `rank_11_score = 0.7915` in `outputs/part_c_results.txt`), a narrow margin showing that the cut-off at ten districts is sensitive to minor score differences and weight shifts near the bottom of the shortlist.

## (d) State Spread & Business Risk
The Top 10 shortlist spans **`5` distinct states** (`top10_states_distinct = 5` in `outputs/part_c_results.txt`: West Bengal, Tamil Nadu, Kerala, Odisha, and Punjab, out of `state_count_tier2 = 12` states). Spreading launch across `5` states creates multi-state operational complexity—such as navigating `5` different state-level logistics, regulatory, and regional marketing setups rather than concentrating resources in one or two states.

## (e) Methodological Caveats
First, the chosen criterion weights (`0.40` growth, `0.30` literacy, `0.30` internet, plus the three alternative weight sets) are a **strategic judgement** rather than an empirical finding from the data. Second, because correlation does not prove causation (`corr_literacy_internet = 0.4018` and `corr_internet_income = 0.8077` in `outputs/part_b_results.txt`), strong indicator scores do not guarantee that literacy or internet penetration will cause brand conversion or sales lift. Third, the underlying dataset reflects **district averages** across a single `2011`–`2021` census interval using **simulated/synthetic values** (`generate_data.py`), which may not capture sub-district pockets, newer post-2021 shifts, or real-world retail execution realities.
