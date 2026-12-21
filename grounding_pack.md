# Grounding Pack — Tier-2 Launch Shortlist Decision

## 1. Grounding Data (Sourced from Committed Outputs)
1. **Cleaned Tier-2 District Count:** `districts_Tier_2 = 107` out of `rows_after_dropping_zero_population = 234` valid joined districts (`outputs/part_a_results.txt`).
2. **Data Cleaning & Imputation Counts:** `duplicate_rows = 12` dropped from `raw_demographic_rows = 248` (`demographic_rows_after_dedupe = 236`), `impossible_literacy = 3` replaced with `median_valid_literacy = 75.4000`, `blank_internet = 14` filled with `mean_internet_observed = 27.9530`, `blank_smartphone = 11` filled with `mean_smartphone_observed = 25.1102`, and `economy_only_rows = 10` (`economy_rows = 246` vs. `inner_merge_rows = 236`) (`outputs/part_a_results.txt`).
3. **Tier-2 Pool Means:** `tier2_mean_growth_pct = 11.3003`, `tier2_mean_literacy_pct = 75.5271`, `tier2_mean_internet_pct = 27.3951`, and `tier2_mean_income_inr = 85338.1682` (`outputs/part_a_results.txt`).
4. **Tier-2 State Count & Top States:** `state_count_tier2 = 12`; `top_state_by_growth = Tamil Nadu` (`top_state_growth_pct = 15.7766`), `top_state_by_literacy = Tamil Nadu` (`top_state_literacy_pct = 81.8444`), and `top_state_by_internet = Kerala` (`top_state_internet_pct = 46.9667`) (`outputs/part_b_results.txt`).
5. **Key Indicator Correlations:** `corr_growth_literacy = 0.1664`, `corr_growth_internet = -0.0237`, `corr_literacy_internet = 0.4018`, `corr_internet_income = 0.8077`, `corr_literacy_income = 0.3111`, with `pairs_above_0_70 = internet_users_pct & per_capita_income_inr` (`pairs_above_0_70_count = 1`) (`outputs/part_b_results.txt`).
6. **Top 3 and Boundary Scores:** `rank_1_district_id = 1225` (`rank_1_score = 1.9207`), `rank_2_district_id = 1130` (`rank_2_score = 1.5845`), `rank_3_district_id = 1150` (`rank_3_score = 1.5521`), `rank_10_district_id = 1167` (`rank_10_score = 0.8868`), and `rank_11_score = 0.7915` (`outputs/part_c_results.txt`).
7. **Full Base Top 10 Shortlist (`outputs/part_c_top10.csv`):**
   * Rank 1: `1225`, `West Bengal`, `Jainagar` (`z_growth = 2.3349`, `z_literacy = 2.1200`, `z_internet = 1.1693`, `score = 1.9207`)
   * Rank 2: `1130`, `Tamil Nadu`, `Jaigarh` (`z_growth = 2.4970`, `z_literacy = 1.3896`, `z_internet = 0.5629`, `score = 1.5845`)
   * Rank 3: `1150`, `Kerala`, `Surnagar` (`z_growth = 1.4684`, `z_literacy = 1.1326`, `z_internet = 2.0833`, `score = 1.5521`)
   * Rank 4: `1146`, `Kerala`, `Shivgarh` (`z_growth = 0.2341`, `z_literacy = 1.6331`, `z_internet = 2.7161`, `score = 1.3984`)
   * Rank 5: `1123`, `Tamil Nadu`, `Devora` (`z_growth = 1.4711`, `z_literacy = 0.6456`, `z_internet = 1.4857`, `score = 1.2279`)
   * Rank 6: `1148`, `Kerala`, `Devganj` (`z_growth = 1.4948`, `z_literacy = 1.2678`, `z_internet = 0.7211`, `score = 1.1946`)
   * Rank 7: `1210`, `Odisha`, `Bhaur` (`z_growth = 2.1119`, `z_literacy = 1.6195`, `z_internet = -0.8608`, `score = 1.0724`)
   * Rank 8: `1125`, `Tamil Nadu`, `Lakpally` (`z_growth = 1.7750`, `z_literacy = 1.0920`, `z_internet = 0.0490`, `score = 1.0523`)
   * Rank 9: `1142`, `Kerala`, `Laknagar` (`z_growth = 0.2970`, `z_literacy = 0.4562`, `z_internet = 2.2239`, `score = 0.9229`)
   * Rank 10: `1167`, `Punjab`, `Ramwada` (`z_growth = 1.5425`, `z_literacy = 1.2678`, `z_internet = -0.3687`, `score = 0.8868`)
8. **Sensitivity Overlaps:** `overlap_with_base_growth = 9`, `overlap_with_base_literacy = 9`, and `overlap_with_base_digital = 7` (`outputs/part_c_results.txt`).
9. **Stable Districts Across All Four Weightings:** `stable_in_all_four_count = 6` and `stable_in_all_four_ids = 1123; 1130; 1146; 1148; 1150; 1225` (`outputs/part_c_results.txt`).
10. **Distinct States in Top 10:** `top10_states_distinct = 5` (`outputs/part_c_results.txt`).

## 2. Decision Guidelines
1. **How Rankings Are Read:** Treat the base score (`0.40 * z_growth + 0.30 * z_literacy + 0.30 * z_internet` over z-scores standardized across the `107` Tier-2 districts) as a structured prioritization aid, while separating the `6` districts stable across all four weightings (`1123; 1130; 1146; 1148; 1150; 1225`) from the `4` weight-sensitive borderline districts (`1210`, `1125`, `1142`, `1167`).
2. **When a Difference Counts as Meaningful:** Compare score gaps against the tight rank-10-to-rank-11 spread (`0.8868 - 0.7915 = 0.0953`) and check whether a district stays in the Top 10 across alternative weightings (where `digital` shifts `3` spots, leaving `7` overlap, versus `9` overlap under `growth` and `literacy`).
3. **Never Recommend on One Number Alone:** Do not select or reject a district based on a single composite score or single indicator (such as `z_internet = 2.7161` in `1146` vs. `z_internet = -0.8608` in `1210`); weigh component balance, weight sensitivity, multi-state spread (`top10_states_distinct = 5`), and commercial/operational readiness together.
4. **Correlation Is Not Causation:** Treat associations—including the high correlation between `internet_users_pct` and `per_capita_income_inr` (`0.8077`, which led to excluding `per_capita_income_inr` from the score) and the moderate `0.4018` correlation between `literacy_pct` and `internet_users_pct`—as descriptive co-movement rather than proof of cause and effect.
5. **Account for Data Scope & Judgements:** Recognize that weights are a strategic judgement, metrics are district-level averages from a single census interval on synthetic data (`generate_data.py`), and any unverified cause must be treated as unknown rather than assumed.
