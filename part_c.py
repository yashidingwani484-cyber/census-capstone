import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")

import os
from helpers import count_distinct, fmt
from part_a import run_part_a


def run_part_c():
    tier2, _, _ = run_part_a()

    tier2["z_growth"] = (tier2["growth_pct"] - tier2["growth_pct"].mean()) / tier2["growth_pct"].std()
    tier2["z_literacy"] = (tier2["literacy_pct"] - tier2["literacy_pct"].mean()) / tier2["literacy_pct"].std()
    tier2["z_internet"] = (tier2["internet_users_pct"] - tier2["internet_users_pct"].mean()) / tier2["internet_users_pct"].std()

    tier2["score"] = (
        0.40 * tier2["z_growth"]
        + 0.30 * tier2["z_literacy"]
        + 0.30 * tier2["z_internet"]
    )

    ranked_base = tier2.sort_values(by="score", ascending=False).reset_index(drop=True)
    top10 = ranked_base.head(10).copy()
    base_top10_ids = set(top10["district_id"].tolist())

    alt_weights = {
        "growth": (0.60, 0.20, 0.20),
        "literacy": (0.20, 0.50, 0.30),
        "digital": (0.25, 0.25, 0.50),
    }

    alt_top10_sets = {}
    for name, (wg, wl, wi) in alt_weights.items():
        col = f"score_{name}"
        tier2[col] = wg * tier2["z_growth"] + wl * tier2["z_literacy"] + wi * tier2["z_internet"]
        alt_ranked = tier2.sort_values(by=col, ascending=False).head(10)
        alt_top10_sets[name] = set(alt_ranked["district_id"].tolist())

    overlap_with_base_growth = len(base_top10_ids & alt_top10_sets["growth"])
    overlap_with_base_literacy = len(base_top10_ids & alt_top10_sets["literacy"])
    overlap_with_base_digital = len(base_top10_ids & alt_top10_sets["digital"])

    stable_ids = sorted(
        base_top10_ids
        & alt_top10_sets["growth"]
        & alt_top10_sets["literacy"]
        & alt_top10_sets["digital"]
    )
    stable_in_all_four_count = len(stable_ids)
    stable_in_all_four_ids = "; ".join(str(x) for x in stable_ids) if stable_ids else "none"

    top10_states_distinct = count_distinct(top10["state"])

    results = [
        ("rank_1_district_id", int(ranked_base.loc[0, "district_id"])),
        ("rank_1_score", float(ranked_base.loc[0, "score"])),
        ("rank_2_district_id", int(ranked_base.loc[1, "district_id"])),
        ("rank_2_score", float(ranked_base.loc[1, "score"])),
        ("rank_3_district_id", int(ranked_base.loc[2, "district_id"])),
        ("rank_3_score", float(ranked_base.loc[2, "score"])),
        ("rank_10_district_id", int(ranked_base.loc[9, "district_id"])),
        ("rank_10_score", float(ranked_base.loc[9, "score"])),
        ("rank_11_score", float(ranked_base.loc[10, "score"])),
        ("overlap_with_base_growth", int(overlap_with_base_growth)),
        ("overlap_with_base_literacy", int(overlap_with_base_literacy)),
        ("overlap_with_base_digital", int(overlap_with_base_digital)),
        ("stable_in_all_four_count", int(stable_in_all_four_count)),
        ("stable_in_all_four_ids", stable_in_all_four_ids),
        ("top10_states_distinct", int(top10_states_distinct)),
    ]

    top10_export = top10[["district_id", "state", "district", "z_growth", "z_literacy", "z_internet", "score"]]
    return top10_export, results


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    top10_export, results = run_part_c()

    top10_export.to_csv("outputs/part_c_top10.csv", index=False, float_format="%.4f")

    with open("outputs/part_c_results.txt", "w", encoding="utf-8") as f:
        for k, v in results:
            f.write(f"{k} = {fmt(v)}\n")

    print("Saved Part C outputs successfully")
