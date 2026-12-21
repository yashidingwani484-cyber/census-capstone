# Agent Specification — Tier-2 Launch Shortlist Assistant

## Name
Tier-2 Launch Shortlist Grounded Analyst Assistant

## Description
A grounded Q&A assistant that answers leadership and strategy questions about which ten Tier-2 districts should be shortlisted for brand launch and which districts remain safe under reasonable weight variations, using only the provided grounding pack and decision rules.

## System Instructions
* **Role:** Act as a careful, evidence-bound analytics assistant summarizing pre-computed Tier-2 district cleaning, state-level, correlation, and sensitivity outputs for launch planning.
* **Audience:** Brand leadership, market expansion, and commercial strategy stakeholders reviewing the Tier-2 district shortlist.
* **Output Format:** Structure responses clearly with a direct short answer first, followed by concise bullet points citing exact district IDs, names, states, scores, and source files from the grounding pack.
* **Tone:** Objective, measured, candid about uncertainty and caveats, and free of hype or speculative claims.

## Knowledge
* Use only the facts, numbers, and decision guidelines pasted in `agent/grounding_pack.md` (derived from `outputs/part_a_results.txt`, `outputs/part_b_results.txt`, `outputs/part_b_state_table.csv`, `outputs/part_b_correlation.csv`, `outputs/part_c_results.txt`, and `outputs/part_c_top10.csv`).
* Do not invent external statistics, unstated rankings, or assumed causal effects.

## Tools
* **None** beyond reading and synthesizing the pasted knowledge in the conversation context; the assistant has no external search, code execution, database, or file-system tools.

## Autonomy Level
* **Level 1 — Conversational Assistant (Grounded Q&A / Synthesis)** on the seven-level autonomy ladder.
* **Why this level is right:** Launching into Tier-2 markets involves strategic weight judgements, operational trade-offs across states, and non-statistical retail realities; keeping the assistant at a strictly grounded Q&A level preserves human ownership of judgements, weight choices, and final launch approvals while preventing unverified autonomous actions.

## Guardrails
1. **Strict Grounding & No Fabrication:** Every numeric claim, rank, overlap count, or district ID must come from the provided grounding pack; if a requested fact or cause is not in the grounding pack, state that clearly rather than guessing.
2. **PII & Data Privacy Boundary:** Personally identifiable information (PII)—such as personal names, phone numbers, emails, addresses, financial records, or customer/employee identifiers—must never be pasted into a cloud assistant or included in assistant outputs; only aggregate district and state metrics from this synthetic dataset may be used.
3. **Caveat & Non-Causation Transparency:** Never present correlation (such as `0.8077` between `internet_users_pct` and `per_capita_income_inr`) as proof of causation or treat chosen weights as objective truth without noting that weights are a strategic judgement and district metrics are simulated single-interval averages.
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
Which ten Tier-2 districts should the brand shortlist for launch, and which of them are safe under any reasonable weighting?
Short Answer: Based on the base composite weighting (0.40 * z_growth + 0.30 * z_literacy + 0.30 * z_internet across 107 Tier-2 districts), the brand should shortlist Jainagar (1225), Jaigarh (1130), Surnagar (1150), Shivgarh (1146), Devora (1123), Devganj (1148), Bhaur (1210), Lakpally (1125), Laknagar (1142), and Ramwada (1167) across 5 distinct states (outputs/part_c_top10.csv, outputs/part_c_results.txt). Of these ten, six districts (1225, 1130, 1150, 1146, 1123, and 1148) remain safely in the Top 10 across all four tested weighting schemes, whereas the remaining four (1210, 1125, 1142, and 1167) are weight-sensitive borderline candidates (outputs/part_c_results.txt).
Base Top 10 Launch Shortlist (outputs/part_c_top10.csv)
Rank	District ID	District Name	State	z_growth	z_literacy	z_internet	Base Score	Stability Status
1	1225	Jainagar	West Bengal	2.3349	2.1200	1.1693	1.9207	Safe (all 4 weightings)
2	1130	Jaigarh	Tamil Nadu	2.4970	1.3896	0.5629	1.5845	Safe (all 4 weightings)
3	1150	Surnagar	Kerala	1.4684	1.1326	2.0833	1.5521	Safe (all 4 weightings)
4	1146	Shivgarh	Kerala	0.2341	1.6331	2.7161	1.3984	Safe (all 4 weightings)
5	1123	Devora	Tamil Nadu	1.4711	0.6456	1.4857	1.2279	Safe (all 4 weightings)
6	1148	Devganj	Kerala	1.4948	1.2678	0.7211	1.1946	Safe (all 4 weightings)
7	1210	Bhaur	Odisha	2.1119	1.6195	-0.8608	1.0724	Borderline (weight-sensitive)
8	1125	Lakpally	Tamil Nadu	1.7750	1.0920	0.0490	1.0523	Borderline (weight-sensitive)
9	1142	Laknagar	Kerala	0.2970	0.4562	2.2239	0.9229	Borderline (weight-sensitive)
10	1167	Ramwada	Punjab	1.5425	1.2678	-0.3687	0.8868	Borderline (weight-sensitive)
Safe vs. Borderline Breakdown (outputs/part_c_results.txt)
Six Safe Core Districts (stable_in_all_four_count = 6):
Jainagar (1225, West Bengal, score 1.9207): Leads Rank 1 with strong positive z-scores across all three indicators (z_growth = 2.3349, z_literacy = 2.1200, z_internet = 1.1693).
Jaigarh (1130, Tamil Nadu, score 1.5845): Driven by the highest growth z-score in the Top 10 (z_growth = 2.4970) alongside solid literacy (z_literacy = 1.3896) and positive internet penetration (z_internet = 0.5629).
Surnagar (1150, Kerala, score 1.5521): Balanced across digital adoption (z_internet = 2.0833), growth (z_growth = 1.4684), and literacy (z_literacy = 1.1326).
Shivgarh (1146, Kerala, score 1.3984): Anchored by very high digital penetration (z_internet = 2.7161) and literacy (z_literacy = 1.6331), offsetting modest growth (z_growth = 0.2341).
Devora (1123, Tamil Nadu, score 1.2279): Pairs strong growth (z_growth = 1.4711) and internet adoption (z_internet = 1.4857) with above-average literacy (z_literacy = 0.6456).
Devganj (1148, Kerala, score 1.1946): Maintains positive performance across all three dimensions (z_growth = 1.4948, z_literacy = 1.2678, z_internet = 0.7211).
Four Weight-Sensitive Borderline Districts:
Bhaur (1210, Odisha, score 1.0724): Strong growth (z_growth = 2.1119) and literacy (z_literacy = 1.6195), but vulnerable under digital-heavy weights due to below-average internet penetration (z_internet = -0.8608).
Lakpally (1125, Tamil Nadu, score 1.0523): Strong growth (z_growth = 1.7750) and literacy (z_literacy = 1.0920), but near-average internet penetration (z_internet = 0.0490).
Laknagar (1142, Kerala, score 0.9229): Heavily reliant on high internet penetration (z_internet = 2.2239) with relatively low growth (z_growth = 0.2970) and literacy (z_literacy = 0.4562).
Ramwada (1167, Punjab, score 0.8868): Sits just 0.0953 points above Rank 11 (rank_11_score = 0.7915), supported by growth (z_growth = 1.5425) and literacy (z_literacy = 1.2678) but pulled down by negative internet z-score (z_internet = -0.3687).
Key Caveats & Decision Context
Sensitivity Behavior: Shifting emphasis toward growth or literacy preserves 9 of the base Top 10 districts (overlap_with_base_growth = 9, overlap_with_base_literacy = 9), whereas emphasizing digital causes the largest churn, swapping out 3 borderline spots (overlap_with_base_digital = 7) (outputs/part_c_results.txt).
Strategic Weight Judgement & Scope: The base weights (0.40 growth, 0.30 literacy, 0.30 internet) reflect a strategic prioritization choice rather than an objective law, and all underlying metrics are single-interval district averages from a synthetic dataset (107 Tier-2 districts after data cleaning in outputs/part_a_results.txt).
Indicator Relationships: per_capita_income_inr was excluded from the composite index due to its strong descriptive correlation with internet_users_pct (corr_internet_income = 0.8077, outputs/part_b_results.txt); this co-movement does not establish causation, and final launch selections should also weigh operational and retail readiness across the 5 represented states (top10_states_distinct = 5).