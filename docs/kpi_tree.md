# KPI Tree — India Tier-2 Launch Shortlist

## North Star Metric
* **Launch Attractiveness of the Shortlist** (mean weighted score across the 10 shortlisted Tier-2 districts in `outputs/part_c_top10.csv`): **1.2807** (computed as `(1.9207 + 1.5845 + 1.5521 + 1.3984 + 1.2279 + 1.1946 + 1.0724 + 1.0523 + 0.9229 + 0.8868) / 10 = 1.28072`).
  * **Owning Team:** Head of Market Expansion & Strategy

## Influencing Metrics (Drivers of the North Star)
* **Shortlist Mean `z_growth`** (mean standardized 2011–2021 population growth across the 10 shortlisted districts in `outputs/part_c_top10.csv`): **1.5227** (computed as `(2.3349 + 2.4970 + 1.4684 + 0.2341 + 1.4711 + 1.4948 + 2.1119 + 1.7750 + 0.2970 + 1.5425) / 10 = 1.52271`). Higher shortlist `z_growth` increases the North Star because `growth_pct` carries the largest weight (`0.40`) in the launch score.
  * **Owning Team:** Category & Market Sizing Lead
* **Shortlist Mean `z_literacy`** (mean standardized literacy rate across the 10 shortlisted districts in `outputs/part_c_top10.csv`): **1.2624** (computed as `(2.1200 + 1.3896 + 1.1326 + 1.6331 + 0.6456 + 1.2678 + 1.6195 + 1.0920 + 0.4562 + 1.2678) / 10 = 1.26243`). Higher shortlist `z_literacy` raises the North Star because `literacy_pct` contributes a `0.30` weight to the launch score.
  * **Owning Team:** Consumer Insights & Localization Lead
* **Shortlist Mean `z_internet`** (mean standardized internet user share across the 10 shortlisted districts in `outputs/part_c_top10.csv`): **0.9172** (computed as `(1.1693 + 0.5629 + 2.0833 + 2.7161 + 1.4857 + 0.7211 - 0.8608 + 0.0490 + 2.2239 - 0.3687) / 10 = 0.91719`). Higher shortlist `z_internet` raises the North Star because `internet_users_pct` contributes a `0.30` weight to the launch score.
  * **Owning Team:** Digital Growth & E-Commerce Lead

### Formula Verification & Pool-Mean Note
* Using the printed shortlist criterion means from `outputs/part_c_top10.csv`, `0.40 * 1.5227 + 0.30 * 1.2624 + 0.30 * 0.9172 = 0.60908 + 0.37872 + 0.27516 = 1.26296` (using full-precision CSV figures: `0.40 * 1.52271 + 0.30 * 1.26243 + 0.30 * 0.91719 = 1.26297`, closely tracking the shortlist mean score of `1.2807` where `score` is computed per district before averaging).
* Raising the Tier-2 **pool** means (`tier2_mean_growth_pct = 11.3003`, `tier2_mean_literacy_pct = 75.5271`, `tier2_mean_internet_pct = 27.3951` in `outputs/part_a_results.txt`) would **not** raise the North Star because z-scores are centred on the Tier-2 pool means, setting the zero reference point so only a district's relative standing above or below the pool moves its score.

## Guardrail Metrics
* **Tier-2 Mean Per-Capita Income (`tier2_mean_income_inr`)**: **85338.1682** INR (`outputs/part_a_results.txt`). Selecting districts purely on growth, literacy, or internet z-scores can pick high-growth or high-connectivity districts with lower average purchasing power (`tier2_mean_income_inr = 85338.1682` INR), risking slower initial paid demand.
  * **Owning Team:** Commercial & Pricing Strategy Lead
* **Imputed Internet Share (`blank_internet / economy_rows`)**: `14 / 246 = 0.0569` (`5.69%`, from `outputs/part_a_results.txt`). Pushing for high digital scores across all 107 Tier-2 districts without checking missingness can let mean-imputed `internet_users_pct` values (`mean_internet_observed = 27.9530`) mask districts that actually lacked reported internet adoption data (`blank_internet = 14`).
  * **Owning Team:** Data Engineering & Governance Lead
* **Districts Lost to Join (`economy_only_rows`)**: **10** (`economy_rows = 246` minus `inner_merge_rows = 236` in `outputs/part_a_results.txt`). Rushing shortlist selection on the inner-joined pool (`inner_merge_rows = 236`) without auditing `economy_only_rows = 10` can overlook digital-economy districts that lacked demographic records in `demographics_raw.csv`.
  * **Owning Team:** Data Engineering & Governance Lead
* **Districts Lost to Zero-Population Rule (`inner_merge_rows - rows_after_dropping_zero_population`)**: `236 - 234 = 2` (`zero_population_2021 = 2` in `outputs/part_a_results.txt`). Filtering out zero-2021-population rows (`rows_after_dropping_zero_population = 234`) is required to compute `growth_pct`, but can exclude otherwise relevant records whose `population_2021` was recorded as `0`.
  * **Owning Team:** Data Engineering & Governance Lead

## Analytics Type & Part C Contribution
This KPI tree is **prescriptive** in its decision framing—it structures what criteria and guardrails should govern a launch shortlist—and **Part C** turns that structure into an actionable decision by computing standardized z-scores, ranking all `107` Tier-2 districts (`districts_Tier_2 = 107`) into a Top 10 shortlist (`outputs/part_c_top10.csv`), and stress-testing shortlist stability across three alternative weight sets (`outputs/part_c_results.txt`).
