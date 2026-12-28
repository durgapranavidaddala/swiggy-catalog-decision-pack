# Part C Findings — Cuisine Investment Recommendation

### (a) Recommended Top Three Cuisines for Catalog Investment
Based on the composite investment score (`0.50 * z_mean_orders + 0.30 * z_mean_rating - 0.20 * z_restaurants`), the three cuisines recommended for catalog investment are:

1. **Biryani (`pick_1`):** Base score of **0.8050** (`pick_1_score`), driven by the highest demand velocity in the catalog at **590.3534** mean monthly orders per restaurant (`mean_orders`), a solid **4.1004** average rating (`mean_rating`), and **116** listed restaurants (`restaurants`) from `outputs/part_b_cuisine_table.csv` and `outputs/part_c_scores.csv`.
2. **South Indian (`pick_2`):** Base score of **0.3730** (`pick_2_score`), combining strong demand at **442.5410** mean monthly orders per restaurant, a high **4.1838** average rating, and **122** listed restaurants.
3. **Mughlai (`pick_3`):** Base score of **0.2326** (`pick_3_score`), supported by **332.2267** mean monthly orders per restaurant, a **4.2032** average rating, and potential headroom under the scoring model with only **75** listed restaurants.

### (b) Stability Under Alternative Weight Sets
* **Stable Pick (`count_stable_in_all_four = 1`):** **Biryani** is the only cuisine that remains in the top three under the base weights and all three alternative scenarios (`top3_demand = Biryani; North Indian; South Indian`, `top3_quality = Desserts; Bakery; Biryani`, and `top3_headroom = Biryani; Mughlai; Bakery`), making it the most robust priority across the tested weight sets for immediate onboarding investment.
* **Conditional Picks:** **South Indian** (stays in top 3 under `demand` weights, drops out under `quality` and `headroom`) and **Mughlai** (stays in top 3 under `headroom` weights, drops out under `demand` and `quality`) are sensitive to strategic priorities. Rather than blanket expansion, investment in South Indian should be targeted toward high-demand neighborhoods, while Mughlai onboarding should focus on under-penetrated zones where potential catalog headroom is highest.

### (c) Cut-Off Gap Between Third and Fourth Place
* The gap between third-ranked **Mughlai** (**0.2326**) and fourth-ranked **Desserts** (**0.2063** in `outputs/part_c_scores.csv`) is narrow at `0.2326 - 0.2063` = **0.0263** points (compared to the much larger `0.8050 - 0.3730` = **0.4320** gap between first and second place).
* This small cut-off margin implies that **Mughlai** and **Desserts** are nearly tied under balanced weights; if leadership shifts emphasis toward customer rating (`quality` weights), **Desserts** (**4.5202** mean rating) ranks first overall while **Mughlai** drops out of the top three (`top3_quality = Desserts; Bakery; Biryani`).

### (d) Analytical Caveats and Data Limitations
* **Correlation vs. Causation:** High historical `mean_orders` per restaurant in a cuisine reflects past observational correlation rather than guaranteed causal demand—onboarding new restaurants in Biryani or Mughlai will not automatically replicate **590.3534** or **332.2267** orders per listing if existing top restaurants already capture prime locations or loyal customer bases.
* **Snapshot Limitation:** The dataset represents a single monthly snapshot of Tier-1 listings, so it cannot capture seasonal demand shifts, multi-month restaurant churn, or whether recent order growth in a cuisine is accelerating or slowing down.
