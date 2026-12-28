# KPI Tree — Swiggy Tier-1 Restaurant Catalog

## 1. North Star Metric
* **Monthly Orders Across Tier-1 Listings (`total_monthly_orders`):** **480255** orders per month across the 8 Tier-1 cities.
  * **Owning Team:** Category Lead (Catalog Strategy & Growth).

## 2. Influencing Metrics (Drivers)
The North Star is the product of Tier-1 restaurant supply and average order demand per listing (`tier1_rows × mean_monthly_orders` = `1257 × 382.0644 = 480254.9508`, which rounds to the North Star of `480255`):

* **Tier-1 Restaurant Listings (`tier1_rows`):** **1257** listed restaurants (from `outputs/part_a_results.txt`).
  * **How it moves the North Star:** Onboarding more quality restaurants in Tier-1 cities expands catalog coverage and can increase total monthly orders if the new listings generate incremental demand.
  * **Owning Team:** Restaurant Onboarding & Supply Acquisition Team.
* **Average Monthly Orders per Restaurant (`mean_monthly_orders`):** **382.0644** orders per restaurant per month (from `outputs/part_a_results.txt`).
  * **How it moves the North Star:** Improving restaurant visibility, pricing fit, and cuisine relevance raises order velocity per listing, multiplying total orders across the catalog.
  * **Owning Team:** Consumer Merchandising & Ranking Team.
* **Mid-Tier Catalog Share (`tier_Mid / tier1_rows`):** `582 / 1257` = **0.4630** (or **46.30%** of Tier-1 listings, using values from `outputs/part_a_results.txt`).
  * **How it moves the North Star:** As a catalog composition metric, shifting listing share toward the Mid price tier (INR 300 to INR 599) changes the overall average order velocity depending on realized demand per listing across tiers.
  * **Owning Team:** Category Planning & Pricing Team.

## 3. Guardrail Metrics
* **Average Customer Rating (`mean_rating_clean`):** **4.0872** out of 5.0000 (from `outputs/part_a_results.txt`).
  * **How pushing the North Star could damage it:** Aggressively onboarding low-quality restaurants just to increase listing count or total orders could dilute overall food and delivery quality, dragging down average customer ratings.
  * **Owning Team:** Restaurant Quality & Partner Operations Team.
* **Chain Restaurant Share (`chain_restaurants / tier1_rows`):** `245 / 1257` = **0.1949** (or **19.49%** of Tier-1 listings, using values from `outputs/part_a_results.txt`).
  * **How pushing the North Star could damage it:** Chasing rapid order growth by over-indexing on large national chains can crowd out local independent restaurants and reduce catalog diversity.
  * **Owning Team:** Independent Partner Relations Team.
* **Blank Rating Share (`blank_rating / rows_after_dedupe`):** `109 / 1620` = **0.0673** (or **6.73%** across all de-duplicated listings, using values from `outputs/part_a_results.txt`).
  * **How pushing the North Star could damage it:** Rushing new listings onto the platform without complete review capture or proper data ingestion increases unrated listings and weakens ranking reliability.
  * **Owning Team:** Catalog Data Engineering Team.

## 4. Analytical Scope Note
This KPI tree is **descriptive** because it breaks down what happened in the current Tier-1 restaurant snapshot and how supply and demand metrics combine to form total monthly orders, whereas Part C adds **prescriptive** decision-making by scoring and ranking which three cuisines should receive new catalog investment.
