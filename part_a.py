import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt


def standardise_state(val):
    if pd.isna(val):
        return val
    cleaned = str(val).strip().lower()
    synonyms = {
        "m.p.": "Madhya Pradesh",
        "u.p.": "Uttar Pradesh",
        "tamilnadu": "Tamil Nadu",
        "w. bengal": "West Bengal",
    }
    if cleaned in synonyms:
        return synonyms[cleaned]
    return cleaned.title()


def run_part_a():
    demo_raw = load_csv("data/demographics_raw.csv")
    econ_raw = load_csv("data/digital_economy_raw.csv")

    fingerprint = {
        "demographics_raw.csv rows": len(demo_raw),
        "digital_economy_raw.csv rows": len(econ_raw),
        "sum of population_2011": int(demo_raw["population_2011"].sum()),
        "sum of per_capita_income_inr": int(econ_raw["per_capita_income_inr"].sum()),
    }

    raw_demographic_rows = len(demo_raw)

    demo = drop_exact_duplicates(demo_raw).copy()
    demographic_rows_after_dedupe = len(demo)
    duplicate_rows = raw_demographic_rows - demographic_rows_after_dedupe

    distinct_state_spellings_before = count_distinct(demo["state"])
    impossible_literacy = int((demo["literacy_pct"] > 100).sum())
    zero_population_2021 = int((demo["population_2021"] == 0).sum())

    economy_rows = len(econ_raw)
    blank_internet = int(econ_raw["internet_users_pct"].isna().sum())
    blank_smartphone = int(econ_raw["smartphone_users_pct"].isna().sum())

    demo["state"] = demo["state"].map(standardise_state)
    distinct_state_after = count_distinct(demo["state"])

    median_valid_literacy = float(demo.loc[demo["literacy_pct"] <= 100, "literacy_pct"].median())
    demo.loc[demo["literacy_pct"] > 100, "literacy_pct"] = median_valid_literacy

    econ = econ_raw.copy()
    mean_internet_observed = float(econ["internet_users_pct"].mean())
    mean_smartphone_observed = float(econ["smartphone_users_pct"].mean())
    econ["internet_users_pct"] = econ["internet_users_pct"].fillna(mean_internet_observed)
    econ["smartphone_users_pct"] = econ["smartphone_users_pct"].fillna(mean_smartphone_observed)

    joined = pd.merge(demo, econ, on="district_id", how="inner")
    inner_merge_rows = len(joined)
    economy_only_rows = economy_rows - inner_merge_rows

    valid_pop = joined[joined["population_2021"] > 0].copy()
    rows_after_dropping_zero_population = len(valid_pop)

    valid_pop["growth_pct"] = (
        (valid_pop["population_2021"] - valid_pop["population_2011"])
        / valid_pop["population_2011"]
        * 100.0
    )

    districts_Tier_1 = int((valid_pop["city_tier"] == "Tier-1").sum())
    districts_Tier_2 = int((valid_pop["city_tier"] == "Tier-2").sum())
    districts_Tier_3 = int((valid_pop["city_tier"] == "Tier-3").sum())

    tier2 = valid_pop[valid_pop["city_tier"] == "Tier-2"].copy()

    tier2_mean_growth_pct = float(tier2["growth_pct"].mean())
    tier2_mean_literacy_pct = float(tier2["literacy_pct"].mean())
    tier2_mean_internet_pct = float(tier2["internet_users_pct"].mean())
    tier2_mean_income_inr = float(tier2["per_capita_income_inr"].mean())

    results = [
        ("raw_demographic_rows", int(raw_demographic_rows)),
        ("duplicate_rows", int(duplicate_rows)),
        ("demographic_rows_after_dedupe", int(demographic_rows_after_dedupe)),
        ("distinct_state_spellings_before", int(distinct_state_spellings_before)),
        ("distinct_state_after", int(distinct_state_after)),
        ("impossible_literacy", int(impossible_literacy)),
        ("zero_population_2021", int(zero_population_2021)),
        ("median_valid_literacy", median_valid_literacy),
        ("blank_internet", int(blank_internet)),
        ("blank_smartphone", int(blank_smartphone)),
        ("mean_internet_observed", mean_internet_observed),
        ("mean_smartphone_observed", mean_smartphone_observed),
        ("economy_rows", int(economy_rows)),
        ("inner_merge_rows", int(inner_merge_rows)),
        ("economy_only_rows", int(economy_only_rows)),
        ("rows_after_dropping_zero_population", int(rows_after_dropping_zero_population)),
        ("districts_Tier_1", districts_Tier_1),
        ("districts_Tier_2", districts_Tier_2),
        ("districts_Tier_3", districts_Tier_3),
        ("tier2_mean_growth_pct", tier2_mean_growth_pct),
        ("tier2_mean_literacy_pct", tier2_mean_literacy_pct),
        ("tier2_mean_internet_pct", tier2_mean_internet_pct),
        ("tier2_mean_income_inr", tier2_mean_income_inr),
    ]

    return tier2, fingerprint, results


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    _, fingerprint, results = run_part_a()

    with open("outputs/fingerprint.txt", "w", encoding="utf-8") as f:
        for k, v in fingerprint.items():
            line = f"{k} = {v}"
            print(line)
            f.write(line + "\n")

    with open("outputs/part_a_results.txt", "w", encoding="utf-8") as f:
        for k, v in results:
            f.write(f"{k} = {fmt(v)}\n")

    print("Saved outputs/fingerprint.txt and outputs/part_a_results.txt")
 