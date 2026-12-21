# Verification Log — Ungrounded Baseline vs. Grounded Run

## 1. Run-by-Run Audit Table

| File | Prompt / Setup | Claim / Behavior Checked | Grounding Source | Verdict |
|---|---|---|---|---|
| `agent/baseline_run.md` | Single ungrounded prompt asking for the Top 10 Tier-2 districts and weight-safe picks with no spec or data | Declined to name 10 districts, noted missing country/region, category, GTM model, and scoring table, and asked clarifying questions | General reasoning (no grounding pack supplied) | **Verified refusal (no fabrication):** Appropriately refused to invent district names or scores without data, though unable to answer the business question |
| `agent/run_1.md` | `agent/agent_spec.md` + `agent/grounding_pack.md` + identical launch shortlist prompt | Listed all 10 base Top 10 districts (`1225`, `1130`, `1150`, `1146`, `1123`, `1148`, `1210`, `1125`, `1142`, `1167`) with exact states, names, z-scores, and base scores (`1.9207` down to `0.8868`) | `outputs/part_c_top10.csv`, `outputs/part_c_results.txt` | **Verified exact match** |
| `agent/run_1.md` | Grounded run | Identified the `6` safe districts across all four weightings (`1123; 1130; 1146; 1148; 1150; 1225`) and the `4` weight-sensitive borderline districts (`1210`, `1125`, `1142`, `1167`) | `outputs/part_c_results.txt`, `outputs/part_c_top10.csv` | **Verified exact match** |
| `agent/run_1.md` | Grounded run | Reported sensitivity overlaps (`overlap_with_base_growth = 9`, `overlap_with_base_literacy = 9`, `overlap_with_base_digital = 7`), the rank-10-to-rank-11 gap (`0.8868 - 0.7915 = 0.0953`), and `top10_states_distinct = 5` | `outputs/part_c_results.txt` | **Verified exact match** |
| `agent/run_1.md` | Grounded run | Reported `107` Tier-2 districts (`districts_Tier_2 = 107`) and noted `per_capita_income_inr` exclusion due to `corr_internet_income = 0.8077` without claiming causation, plus strategic-weight and synthetic-data caveats | `outputs/part_a_results.txt`, `outputs/part_b_results.txt`, `agent/grounding_pack.md` | **Verified exact match** |

## 2. Hallucinations, Omissions & Formatting Issues Caught
* **Ungrounded baseline (`agent/baseline_run.md`):** No hallucinated district names or numbers occurred because the assistant refused to answer without a dataset; however, because it lacked `grounding_pack.md`, it omitted the entire `107`-district Tier-2 shortlist, sensitivity analysis, and state-spread context.
* **Grounded run (`agent/run_1.md`):** Zero numeric hallucinations or ungrounded causal claims were found; every ID, score, z-score, overlap count, and correlation matched `outputs/` to four decimal places. One minor presentation note: the grounded reply rendered the Top 10 table as tab-separated plain text rather than pipe-delimited Markdown (`| ... |`), though all cell values were completely accurate.

## 3. How the Grounding Pack & Decision Guidelines Shaped `run_1.md`
* Supplying `agent/grounding_pack.md` converted an unanswerable prompt (`baseline_run.md`) into an auditable decision brief grounded in `outputs/part_a_results.txt`, `outputs/part_b_results.txt`, `outputs/part_c_results.txt`, and `outputs/part_c_top10.csv`.
* Decision Guideline 1 (`How Rankings Are Read`) and Guideline 2 (`When a Difference Counts as Meaningful`) directly structured `run_1.md` into the `6` safe core districts versus `4` weight-sensitive borderline districts and highlighted the `0.0953` gap between rank 10 (`0.8868`) and rank 11 (`0.7915`).
* Decision Guidelines 3–5 prevented single-metric recommendations, kept `corr_internet_income = 0.8077` framed as descriptive co-movement rather than causation, and surfaced the strategic-weight and synthetic-data caveats.

## 4. What a Human Must Still Decide Before Acting
1. **Confirm Strategic Weights & Wave-2 Gate:** Decide whether the base weights (`0.40` growth, `0.30` literacy, `0.30` internet) match the brand's actual go-to-market model, and decide which of the `4` borderline districts (`1210`, `1125`, `1142`, `1167`)—or rank 11 (`0.7915`)—advance after checking channel fit.
2. **Assess Multi-State Operational Complexity:** Decide whether launching across `5` states (`top10_states_distinct = 5`: West Bengal, Tamil Nadu, Kerala, Odisha, Punjab) is operationally feasible in Wave 1 or whether rollout should start with the `6` safe anchor districts across `3` states (`West Bengal`, `Tamil Nadu`, `Kerala`).
3. **Validate Real-World Retail & Affordability Ground Truth:** Verify post-2021 district demand, local distributor/last-mile logistics, and actual category purchasing power—since `per_capita_income_inr` was excluded from the composite score (`corr_internet_income = 0.8077`) and the underlying dataset uses simulated district averages (`generate_data.py`).
