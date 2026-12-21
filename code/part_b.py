import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")

import os
import pandas as pd
from helpers import count_distinct, fmt
from part_a import run_part_a


def run_part_b():
    tier2, _, _ = run_part_a()

    state_table = pd.DataFrame({
        "districts": tier2.groupby("state")["district_id"].count(),
        "mean_growth_pct": tier2.groupby("state")["growth_pct"].mean(),
        "mean_literacy_pct": tier2.groupby("state")["literacy_pct"].mean(),
        "mean_internet_pct": tier2.groupby("state")["internet_users_pct"].mean(),
    }).sort_values(by="mean_growth_pct", ascending=False)

    state_count_tier2 = count_distinct(tier2["state"])

    top_state_by_growth = state_table.index[0]
    top_state_growth_pct = float(state_table.iloc[0]["mean_growth_pct"])

    by_lit = state_table.sort_values(by="mean_literacy_pct", ascending=False)
    top_state_by_literacy = by_lit.index[0]
    top_state_literacy_pct = float(by_lit.iloc[0]["mean_literacy_pct"])

    by_net = state_table.sort_values(by="mean_internet_pct", ascending=False)
    top_state_by_internet = by_net.index[0]
    top_state_internet_pct = float(by_net.iloc[0]["mean_internet_pct"])

    indicators = ["growth_pct", "literacy_pct", "internet_users_pct", "per_capita_income_inr"]
    corr_matrix = tier2[indicators].corr()

    corr_growth_literacy = float(corr_matrix.loc["growth_pct", "literacy_pct"])
    corr_growth_internet = float(corr_matrix.loc["growth_pct", "internet_users_pct"])
    corr_literacy_internet = float(corr_matrix.loc["literacy_pct", "internet_users_pct"])
    corr_internet_income = float(corr_matrix.loc["internet_users_pct", "per_capita_income_inr"])
    corr_literacy_income = float(corr_matrix.loc["literacy_pct", "per_capita_income_inr"])

    pairs = []
    for i in range(len(indicators)):
        for j in range(i + 1, len(indicators)):
            a, b = indicators[i], indicators[j]
            if abs(corr_matrix.loc[a, b]) > 0.70:
                pairs.append(f"{a} & {b}")

    pairs_above_0_70 = "; ".join(pairs) if pairs else "none"
    pairs_above_0_70_count = len(pairs)

    results = [
        ("state_count_tier2", int(state_count_tier2)),
        ("top_state_by_growth", top_state_by_growth),
        ("top_state_growth_pct", top_state_growth_pct),
        ("top_state_by_literacy", top_state_by_literacy),
        ("top_state_literacy_pct", top_state_literacy_pct),
        ("top_state_by_internet", top_state_by_internet),
        ("top_state_internet_pct", top_state_internet_pct),
        ("corr_growth_literacy", corr_growth_literacy),
        ("corr_growth_internet", corr_growth_internet),
        ("corr_literacy_internet", corr_literacy_internet),
        ("corr_internet_income", corr_internet_income),
        ("corr_literacy_income", corr_literacy_income),
        ("pairs_above_0_70", pairs_above_0_70),
        ("pairs_above_0_70_count", int(pairs_above_0_70_count)),
    ]

    return state_table, corr_matrix, results


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    state_table, corr_matrix, results = run_part_b()

    state_table.to_csv("outputs/part_b_state_table.csv", index_label="state", float_format="%.4f")
    corr_matrix.to_csv("outputs/part_b_correlation.csv", index_label="indicator", float_format="%.4f")

    with open("outputs/part_b_results.txt", "w", encoding="utf-8") as f:
        for k, v in results:
            f.write(f"{k} = {fmt(v)}\n")

    print("Saved Part B outputs successfully")
