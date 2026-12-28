# Chart Specification — Swiggy Tier-1 Catalog Investment Dashboard

## Chart 1: Composite Investment Score by Cuisine (Base Weights)
* **Question Answered:** Which three cuisines rank highest for new catalog investment when balancing demand velocity, rating quality, and competitive headroom?
* **Chart Type & Justifying Rule:** **Horizontal Bar Chart** — justified by the **comparison** rule, as it clearly compares discrete cuisine categories on a single continuous ranking metric and keeps long cuisine labels easy to read.
* **Axes & Units:**
  * **X-axis:** Composite Investment Score (`score`, unitless standardized z-score index), with **0.0000** as the center reference line so negative scores extend to the left and positive scores extend to the right.
  * **Y-axis:** Cuisine (`cuisine`, 12 discrete Tier-1 cuisine categories sorted descending by `score`).
* **Zero Baseline:** Yes, the chart uses **0.0000** (the catalog average z-score benchmark) as its zero reference line. Anchoring bars to a true zero reference line avoids visual distortion by ensuring bar lengths and directions reflect exact differences above and below the catalog benchmark.
* **Colour Usage:** Categorical **hue** using a color-blind-friendly Okabe-Ito palette: **orange (`#E69F00`)** to highlight the top three recommended cuisines (`Biryani`, `South Indian`, `Mughlai`) and **neutral slate grey (`#999999`)** for the remaining nine cuisines (no rainbow palette).
* **Table of Values (copied from `outputs/part_c_scores.csv`):**

| cuisine | z_mean_orders | z_mean_rating | z_restaurants | score |
| :--- | :--- | :--- | :--- | :--- |
| Biryani | 1.7766 | -0.0978 | 0.2697 | 0.8050 |
| South Indian | 0.7182 | 0.3220 | 0.4136 | 0.3730 |
| Mughlai | -0.0717 | 0.4192 | -0.7133 | 0.2326 |
| Desserts | -0.8798 | 2.0143 | -0.2098 | 0.2063 |
| Bakery | -0.7167 | 1.1836 | -0.8332 | 0.1634 |
| North Indian | 1.1897 | -0.2835 | 2.0920 | 0.0914 |
| Pizza | -0.0725 | -0.5402 | -0.1858 | -0.1612 |
| Healthy Bowls | -1.3747 | 0.6958 | -1.1689 | -0.2448 |
| Fast Food | 0.8845 | -1.5470 | 1.2048 | -0.2628 |
| Street Food | -0.4281 | -0.7859 | -0.7852 | -0.2928 |
| Chinese | 0.2725 | -1.1554 | 0.8692 | -0.3842 |
| Continental | -1.2979 | -0.2251 | -0.9531 | -0.5259 |

---

## Chart 2: Per-Restaurant Demand vs. Catalog Supply by Cuisine
* **Question Answered:** How do per-restaurant monthly orders compare against existing restaurant supply across cuisines, and why does total volume mislead?
* **Chart Type & Justifying Rule:** **Scatter Plot** — justified by the **relationship** rule, showing the two-variable relationship between existing restaurant supply (`restaurants`) and average monthly order velocity (`mean_orders`) across all 12 cuisines.
* **Axes & Units:**
  * **X-axis:** Listed Tier-1 Restaurants (`restaurants`, count of restaurant listings).
  * **Y-axis:** Mean Monthly Orders per Restaurant (`mean_orders`, orders per listing per month).
* **Zero Baseline:** Both axes start at **0** (`0` restaurants and `0` monthly orders). Maintaining a true zero baseline prevents visual distortion by keeping point distances proportional to actual order volume and listing counts.
* **Colour Usage:** **Saturation** of a single color-blind-friendly **blue (`#0072B2`)** mapped to ordered magnitude (`mean_rating` from `3.8124` to `4.5202`), where darker saturation indicates higher customer rating quality (no rainbow palette).
* **Table of Values (copied from `outputs/part_b_cuisine_table.csv`):**

| cuisine | restaurants | total_orders | mean_orders | mean_rating |
| :--- | :--- | :--- | :--- | :--- |
| North Indian | 192 | 97609 | 508.3802 | 4.0635 |
| Fast Food | 155 | 72194 | 465.7677 | 3.8124 |
| Biryani | 116 | 68481 | 590.3534 | 4.1004 |
| South Indian | 122 | 53990 | 442.5410 | 4.1838 |
| Chinese | 141 | 53622 | 380.2979 | 3.8902 |
| Pizza | 97 | 32215 | 332.1134 | 4.0125 |
| Mughlai | 75 | 24917 | 332.2267 | 4.2032 |
| Street Food | 72 | 20337 | 282.4583 | 3.9636 |
| Bakery | 70 | 16951 | 242.1571 | 4.3551 |
| Desserts | 96 | 21060 | 219.3750 | 4.5202 |
| Continental | 65 | 10464 | 160.9846 | 4.0751 |
| Healthy Bowls | 56 | 8415 | 150.2679 | 4.2581 |

---

## Chart 3: Mean Monthly Orders per Restaurant by Price Tier
* **Question Answered:** Which price tier generates the highest average monthly order demand per restaurant across Tier-1 cities?
* **Chart Type & Justifying Rule:** **Vertical Column Chart** — justified by the **comparison** rule, comparing four ordered price tiers (`Budget`, `Mid`, `Premium`, `Luxe`) on average order velocity.
* **Axes & Units:**
  * **X-axis:** Price Tier (`price_tier`, ordered categories: `Budget < INR 300`, `Mid INR 300–599`, `Premium INR 600–999`, `Luxe >= INR 1000`).
  * **Y-axis:** Mean Monthly Orders per Restaurant (`mean_orders`, orders per listing per month).
* **Zero Baseline:** Yes, the Y-axis starts at **0.0000** orders. Starting at zero avoids visual distortion by ensuring column heights remain directly proportional to actual average orders across the four price tiers.
* **Colour Usage:** Categorical **hue** using a color-blind-friendly palette: **bluish-green (`#009E73`)** for the leading `Mid` tier and **light grey (`#BBBBBB`)** for `Budget`, `Premium`, and `Luxe` (no rainbow palette).
* **Table of Values (copied from `outputs/part_b_tier_table.csv`):**

| price_tier | restaurants | total_orders | mean_orders |
| :--- | :--- | :--- | :--- |
| Mid | 582 | 252088 | 433.1409 |
| Budget | 427 | 154358 | 361.4941 |
| Premium | 203 | 66050 | 325.3695 |
| Luxe | 45 | 7759 | 172.4222 |

---

## Dashboard Layout & Interactive Filtering
The three charts sit on a single **tiled layout** dashboard (avoiding overlapping floating boxes): **Chart 1** occupies the left half as the primary decision view, **Chart 2** sits in the top-right quadrant, and **Chart 3** sits in the bottom-right quadrant. **Chart 1 (Composite Investment Score by Cuisine)** acts as the master interactive selector—clicking any cuisine bar **highlights** that cuisine's supply-demand point in Chart 2 and **filters** Chart 3 to show that specific cuisine's order velocity across price tiers. In addition, the reader gets a top-level **City (`city`) dropdown filter** (allowing the Category Lead to view all 8 Tier-1 cities combined or isolate individual cities like Mumbai, Delhi, or Bengaluru); selecting a city dynamically recalculates restaurant counts, mean orders, ratings, and z-scores across all 12 cuisines within the selected city from the cleaned Tier-1 dataset (since z-scores require comparing all cuisines together rather than a single isolated cuisine).
