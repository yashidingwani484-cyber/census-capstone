# Part B Findings — State View & Indicator Overlap

## (a) Top States Across Criteria & Dominance
Across the `12` Tier-2 states (`state_count_tier2 = 12` in `outputs/part_b_results.txt`), **Tamil Nadu** ranks first on mean population growth (`top_state_by_growth = Tamil Nadu`, `top_state_growth_pct = 15.7766%`) and first on mean literacy (`top_state_by_literacy = Tamil Nadu`, `top_state_literacy_pct = 81.8444%`), while **Kerala** ranks first on mean internet adoption (`top_state_by_internet = Kerala`, `top_state_internet_pct = 46.9667%`). Because growth and literacy are led by Tamil Nadu whereas internet adoption is led by Kerala, no single state dominates every dimension simultaneously.

## (b) Correlation Above 0.70 & Weighting Decision
In `outputs/part_b_results.txt` and `outputs/part_b_correlation.csv`, the only indicator pair with an absolute correlation above `0.70` is **`internet_users_pct & per_capita_income_inr`** (`pairs_above_0_70 = internet_users_pct & per_capita_income_inr`, `pairs_above_0_70_count = 1`, with `corr_internet_income = 0.8077`). Because `internet_users_pct` and `per_capita_income_inr` move strongly together (`0.8077`), **`per_capita_income_inr` is excluded from the Part C launch score (gets `0` weight)** while `internet_users_pct` is retained; weighting both would double-count essentially the same underlying purchasing-power/digital-readiness signal and overstate districts strong on that dimension.

## (c) Low-Overlap Indicators as Separate Criteria
In `outputs/part_b_results.txt`, `growth_pct` has very low correlation with both `literacy_pct` (`corr_growth_literacy = 0.1664`) and `internet_users_pct` (`corr_growth_internet = -0.0237`), while `literacy_pct` and `internet_users_pct` show moderate correlation (`corr_literacy_internet = 0.4018`) and `literacy_pct` has a modest correlation with income (`corr_literacy_income = 0.3111`). Because `growth_pct` is nearly independent of literacy and internet adoption—and literacy vs. internet adoption are only moderately linked—each adds distinct information rather than repeating the exact same ranking.

## (d) Lurking Variable Between Literacy and Internet Use
Urbanisation or local infrastructure infrastructure could act as a lurking variable that drives both higher literacy and higher internet adoption in a district without literacy itself causing internet use.

## (e) Limitation of District Averages for Brand Reach
A district-level mean averages across the whole Tier-2 district (`districts_Tier_2 = 107` in `outputs/part_a_results.txt`) and can overstate or understate actual consumer reach in the specific towns, neighborhoods, or digital channels where the brand can realistically distribute and acquire shoppers.
