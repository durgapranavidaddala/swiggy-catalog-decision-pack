import os
import sys

sys.path.insert(0, ".")
sys.path.insert(0, "code")

import pandas as pd
from helpers import fmt
from part_b import run_part_b

def run_part_c():
    cuisine_table, _, _, _ = run_part_b()

    df = cuisine_table.reset_index()[["cuisine", "mean_orders", "mean_rating", "restaurants"]].copy()

    # 1. Standardise each criterion across the 12 cuisines (z-score)
    df["z_mean_orders"] = (df["mean_orders"] - df["mean_orders"].mean()) / df["mean_orders"].std()
    df["z_mean_rating"] = (df["mean_rating"] - df["mean_rating"].mean()) / df["mean_rating"].std()
    df["z_restaurants"] = (df["restaurants"] - df["restaurants"].mean()) / df["restaurants"].std()

    # 2. Base weighted score
    df["score"] = (
        0.50 * df["z_mean_orders"]
        + 0.30 * df["z_mean_rating"]
        - 0.20 * df["z_restaurants"]
    )

    scores_table = df[["cuisine", "z_mean_orders", "z_mean_rating", "z_restaurants", "score"]].sort_values(
        by="score", ascending=False
    ).reset_index(drop=True)

    pick_1 = scores_table.loc[0, "cuisine"]
    pick_2 = scores_table.loc[1, "cuisine"]
    pick_3 = scores_table.loc[2, "cuisine"]
    pick_1_score = float(scores_table.loc[0, "score"])
    pick_2_score = float(scores_table.loc[1, "score"])
    pick_3_score = float(scores_table.loc[2, "score"])

    base_top3 = [pick_1, pick_2, pick_3]

    # 3. Sensitivity check across three alternative weight sets
    weight_sets = {
        "demand":   (0.70, 0.20, -0.10),
        "quality":  (0.30, 0.50, -0.20),
        "headroom": (0.40, 0.20, -0.40),
    }

    alt_top3_lists = {}
    alt_top3_strings = {}

    for name, (w_ord, w_rat, w_res) in weight_sets.items():
        alt_score = (
            w_ord * df["z_mean_orders"]
            + w_rat * df["z_mean_rating"]
            + w_res * df["z_restaurants"]
        )
        temp = pd.DataFrame({"cuisine": df["cuisine"], "alt_score": alt_score}).sort_values(
            by="alt_score", ascending=False
        )
        top3 = list(temp["cuisine"].head(3))
        alt_top3_lists[name] = top3
        alt_top3_strings[name] = "; ".join(top3)

    stable_picks = [
        c for c in base_top3
        if c in alt_top3_lists["demand"]
        and c in alt_top3_lists["quality"]
        and c in alt_top3_lists["headroom"]
    ]
    stable_in_all_four = "; ".join(stable_picks) if stable_picks else "none"
    count_stable_in_all_four = len(stable_picks)

    results = [
        ("pick_1", pick_1),
        ("pick_2", pick_2),
        ("pick_3", pick_3),
        ("pick_1_score", pick_1_score),
        ("pick_2_score", pick_2_score),
        ("pick_3_score", pick_3_score),
        ("top3_demand", alt_top3_strings["demand"]),
        ("top3_quality", alt_top3_strings["quality"]),
        ("top3_headroom", alt_top3_strings["headroom"]),
        ("stable_in_all_four", stable_in_all_four),
        ("count_stable_in_all_four", count_stable_in_all_four),
    ]

    return scores_table, results

if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    scores_table, results = run_part_c()

    scores_table.to_csv("outputs/part_c_scores.csv", index=False, float_format="%.4f")

    with open("outputs/part_c_results.txt", "w") as f:
        for key, val in results:
            f.write(f"{key} = {fmt(val)}\n")

    for key, val in results:
        print(f"{key} = {fmt(val)}")
