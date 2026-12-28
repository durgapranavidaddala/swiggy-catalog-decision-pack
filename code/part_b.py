import os
import sys

sys.path.insert(0, ".")
sys.path.insert(0, "code")

import pandas as pd
from helpers import fmt, welch_test
from part_a import get_clean_data

def run_part_b():
    df_tier1, _, _, _ = get_clean_data()

    # 1. Cuisine table (sorted by total_orders descending)
    g_cuisine = df_tier1.groupby("cuisine")
    cuisine_table = pd.DataFrame({
        "restaurants": g_cuisine["monthly_orders"].count(),
        "total_orders": g_cuisine["monthly_orders"].sum(),
        "mean_orders": g_cuisine["monthly_orders"].mean(),
        "mean_rating": g_cuisine["rating"].mean(),
    }).sort_values(by="total_orders", ascending=False)

    top_cuisine_by_total_orders = cuisine_table.index[0]
    top_cuisine_total_orders = int(cuisine_table["total_orders"].iloc[0])

    cuisine_by_mean = cuisine_table.sort_values(by="mean_orders", ascending=False)
    top_cuisine_by_mean_orders = cuisine_by_mean.index[0]
    top_cuisine_mean_orders = float(cuisine_by_mean["mean_orders"].iloc[0])

    # 2. Price tier table (sorted by mean_orders descending)
    g_tier = df_tier1.groupby("price_tier")
    tier_table = pd.DataFrame({
        "restaurants": g_tier["monthly_orders"].count(),
        "total_orders": g_tier["monthly_orders"].sum(),
        "mean_orders": g_tier["monthly_orders"].mean(),
    }).sort_values(by="mean_orders", ascending=False)

    top_price_tier_by_mean_orders = tier_table.index[0]
    mean_orders_Budget = float(tier_table.loc["Budget", "mean_orders"])
    mean_orders_Mid = float(tier_table.loc["Mid", "mean_orders"])
    mean_orders_Premium = float(tier_table.loc["Premium", "mean_orders"])
    mean_orders_Luxe = float(tier_table.loc["Luxe", "mean_orders"])

    # 3. Cuisine | Price tier cell table (keep cells with >= 10 restaurants, sorted by mean_orders descending)
    df_tier1["cell"] = df_tier1["cuisine"] + " | " + df_tier1["price_tier"]
    g_cell = df_tier1.groupby("cell")
    cell_table = pd.DataFrame({
        "restaurants": g_cell["monthly_orders"].count(),
        "mean_orders": g_cell["monthly_orders"].mean(),
    })
    cell_table = cell_table[cell_table["restaurants"] >= 10].sort_values(by="mean_orders", ascending=False)

    cells_with_10_or_more = len(cell_table)
    best_cell = cell_table.index[0]
    best_cell_mean_orders = float(cell_table["mean_orders"].iloc[0])

    # 4. Hypothesis tests (alpha = 0.05)
    a1 = df_tier1.loc[df_tier1["price_tier"] == "Premium", "monthly_orders"]
    b1 = df_tier1.loc[df_tier1["price_tier"] == "Mid", "monthly_orders"]
    test1_mean_a, test1_mean_b, test1_t, test1_df, test1_p_one_tail = welch_test(a1, b1)
    test1_reject_h0 = bool(test1_p_one_tail < 0.05)

    a2 = df_tier1.loc[df_tier1["cuisine"] == "Pizza", "monthly_orders"]
    b2 = df_tier1.loc[df_tier1["cuisine"] == "Mughlai", "monthly_orders"]
    test2_mean_a, test2_mean_b, test2_t, test2_df, test2_p_one_tail = welch_test(a2, b2)
    test2_reject_h0 = bool(test2_p_one_tail < 0.05)

    results = [
        ("top_cuisine_by_total_orders", top_cuisine_by_total_orders),
        ("top_cuisine_total_orders", top_cuisine_total_orders),
        ("top_cuisine_by_mean_orders", top_cuisine_by_mean_orders),
        ("top_cuisine_mean_orders", top_cuisine_mean_orders),
        ("top_price_tier_by_mean_orders", top_price_tier_by_mean_orders),
        ("mean_orders_Budget", mean_orders_Budget),
        ("mean_orders_Mid", mean_orders_Mid),
        ("mean_orders_Premium", mean_orders_Premium),
        ("mean_orders_Luxe", mean_orders_Luxe),
        ("cells_with_10_or_more", cells_with_10_or_more),
        ("best_cell", best_cell),
        ("best_cell_mean_orders", best_cell_mean_orders),
        ("test1_mean_a", test1_mean_a),
        ("test1_mean_b", test1_mean_b),
        ("test1_t", test1_t),
        ("test1_df", test1_df),
        ("test1_p_one_tail", test1_p_one_tail),
        ("test1_reject_h0", test1_reject_h0),
        ("test2_mean_a", test2_mean_a),
        ("test2_mean_b", test2_mean_b),
        ("test2_t", test2_t),
        ("test2_df", test2_df),
        ("test2_p_one_tail", test2_p_one_tail),
        ("test2_reject_h0", test2_reject_h0),
    ]

    return cuisine_table, tier_table, cell_table, results

if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    cuisine_table, tier_table, cell_table, results = run_part_b()

    cuisine_table.to_csv("outputs/part_b_cuisine_table.csv", index_label="cuisine", float_format="%.4f")
    tier_table.to_csv("outputs/part_b_tier_table.csv", index_label="price_tier", float_format="%.4f")
    cell_table.to_csv("outputs/part_b_cell_table.csv", index_label="cell", float_format="%.4f")

    with open("outputs/part_b_results.txt", "w") as f:
        for key, val in results:
            f.write(f"{key} = {fmt(val)}\n")

    for key, val in results:
        print(f"{key} = {fmt(val)}")
