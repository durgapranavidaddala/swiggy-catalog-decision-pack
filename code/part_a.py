import os
import sys

sys.path.insert(0, ".")

import pandas as pd
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

TIER1_CITIES = [
    "Mumbai", "Delhi", "Bengaluru", "Hyderabad",
    "Chennai", "Kolkata", "Pune", "Ahmedabad"
]

CITY_SYNONYMS = {
    "bangalore": "Bengaluru",
    "new delhi": "Delhi",
    "bombay": "Mumbai",
    "calcutta": "Kolkata",
    "madras": "Chennai",
}


def clean_city(val):
    s = str(val).strip().lower()
    if s in CITY_SYNONYMS:
        return CITY_SYNONYMS[s]
    return s.title()


def clean_cuisine(val):
    s = str(val).strip().lower().replace("-", " ")
    if s == "fastfood":
        s = "fast food"
    return s.title()


def clean_is_chain(val):
    s = str(val).strip().lower()
    if s in ("yes", "y"):
        return 1
    return 0


def assign_price_tier(price):
    if price < 300:
        return "Budget"
    elif price <= 599:
        return "Mid"
    elif price <= 999:
        return "Premium"
    else:
        return "Luxe"


def get_clean_data():
    df_raw = load_csv("data/restaurants_raw.csv")
    raw_rows = len(df_raw)

    # 1. Drop exact duplicate rows (keep first occurrence)
    df = drop_exact_duplicates(df_raw).copy()
    rows_after_dedupe = len(df)
    duplicate_rows = raw_rows - rows_after_dedupe

    # 2. Count defects (after dedupe, before replacement)
    blank_rating = int(df["rating"].isna().sum())
    impossible_rating = int((df["rating"] > 5).sum())
    impossible_price = int((df["price_for_two"] > 3000).sum())
    negative_orders = int((df["monthly_orders"] < 0).sum())
    distinct_city_spellings_before = count_distinct(df["city"])
    distinct_cuisine_spellings_before = count_distinct(df["cuisine"])
    invalid_is_chain = int((~df["is_chain"].isin(["Yes", "No"])).sum())

    # 3. Standardise text columns
    df["city"] = df["city"].map(clean_city)
    df["cuisine"] = df["cuisine"].map(clean_cuisine)
    df["is_chain"] = df["is_chain"].map(clean_is_chain)

    distinct_city_after = count_distinct(df["city"])
    distinct_cuisine_after = count_distinct(df["cuisine"])

    # 4. Replace impossible values with median of valid values (computed before replacement)
    median_valid_rating = float(df.loc[df["rating"] <= 5, "rating"].median())
    median_valid_price = float(df.loc[df["price_for_two"] <= 3000, "price_for_two"].median())
    median_valid_orders = float(df.loc[df["monthly_orders"] >= 0, "monthly_orders"].median())

    df.loc[df["rating"] > 5, "rating"] = median_valid_rating
    df.loc[df["price_for_two"] > 3000, "price_for_two"] = median_valid_price
    df.loc[df["monthly_orders"] < 0, "monthly_orders"] = median_valid_orders

    # 5. Fill blank ratings with observed mean (computed after step 4, before filling)
    mean_rating_observed = float(df["rating"].mean())
    df["rating"] = df["rating"].fillna(mean_rating_observed)

    # 6. Scope filter: keep only the 8 Tier-1 cities
    df_tier1 = df[df["city"].isin(TIER1_CITIES)].copy()
    tier1_rows = len(df_tier1)
    tier2_rows_excluded = rows_after_dedupe - tier1_rows

    # 7. Assign price_tier
    df_tier1["price_tier"] = df_tier1["price_for_two"].map(assign_price_tier)

    chain_restaurants = int((df_tier1["is_chain"] == 1).sum())
    tier_Budget = int((df_tier1["price_tier"] == "Budget").sum())
    tier_Mid = int((df_tier1["price_tier"] == "Mid").sum())
    tier_Premium = int((df_tier1["price_tier"] == "Premium").sum())
    tier_Luxe = int((df_tier1["price_tier"] == "Luxe").sum())
    total_monthly_orders = int(df_tier1["monthly_orders"].sum())
    mean_monthly_orders = float(df_tier1["monthly_orders"].mean())
    mean_rating_clean = float(df_tier1["rating"].mean())

    results = [
        ("raw_rows", raw_rows),
        ("duplicate_rows", duplicate_rows),
        ("rows_after_dedupe", rows_after_dedupe),
        ("blank_rating", blank_rating),
        ("impossible_rating", impossible_rating),
        ("impossible_price", impossible_price),
        ("negative_orders", negative_orders),
        ("distinct_city_spellings_before", distinct_city_spellings_before),
        ("distinct_cuisine_spellings_before", distinct_cuisine_spellings_before),
        ("distinct_city_after", distinct_city_after),
        ("distinct_cuisine_after", distinct_cuisine_after),
        ("median_valid_rating", median_valid_rating),
        ("median_valid_price", median_valid_price),
        ("median_valid_orders", median_valid_orders),
        ("mean_rating_observed", mean_rating_observed),
        ("tier1_rows", tier1_rows),
        ("tier2_rows_excluded", tier2_rows_excluded),
        ("chain_restaurants", chain_restaurants),
        ("tier_Budget", tier_Budget),
        ("tier_Mid", tier_Mid),
        ("tier_Premium", tier_Premium),
        ("tier_Luxe", tier_Luxe),
        ("total_monthly_orders", total_monthly_orders),
        ("mean_monthly_orders", mean_monthly_orders),
        ("mean_rating_clean", mean_rating_clean),
    ]

    fingerprint = [
        f"restaurants_raw.csv rows = {int(raw_rows)}",
        f"sum of monthly_orders = {int(df_raw['monthly_orders'].sum())}",
        f"sum of price_for_two = {int(df_raw['price_for_two'].sum())}",
    ]

    return df_tier1, results, fingerprint, invalid_is_chain


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    _, results, fingerprint, invalid_is_chain = get_clean_data()

    with open("outputs/fingerprint.txt", "w") as f:
        for line in fingerprint:
            f.write(line + "\n")

    with open("outputs/part_a_results.txt", "w") as f:
        for key, val in results:
            f.write(f"{key} = {fmt(val)}\n")

    for line in fingerprint:
        print(line)
    print("-" * 40)
    for key, val in results:
        print(f"{key} = {fmt(val)}")
    print("Non-standard is_chain values =", invalid_is_chain)
