# Part B Findings — Cuisine, Price Tier, and Hypothesis Tests

### (a) Top Cuisine by Total Orders vs. Mean Orders per Restaurant
* **North Indian** is first by total monthly orders with **97609** orders (`top_cuisine_total_orders`), whereas **Biryani** is first by mean monthly orders per restaurant with **590.3534** orders (`top_cuisine_mean_orders`).
* The two differ because total orders reward cuisines that simply have a large number of listed restaurants, whereas mean orders per restaurant measure observed orders per restaurant regardless of catalog size.

### (b) Leading Price Tier and Best Cuisine-and-Price Cell
* **Mid** (INR 300 to INR 599) is the leading price tier with a mean of **433.1409** monthly orders per restaurant (`mean_orders_Mid`), ahead of **Budget** (**361.4941**), **Premium** (**325.3695**), and **Luxe** (**172.4222**).
* Across the **26** cuisine-and-price cells with at least 10 restaurants (`cells_with_10_or_more`), **Biryani | Mid** is the best-performing cell with **627.2469** mean monthly orders per restaurant (`best_cell_mean_orders`).

### (c) Test 1: Premium vs. Mid Price Tier (`alpha = 0.05`)
* **Hypotheses:** $H_0$: $\text{mean}(\text{Premium}) \ge \text{mean}(\text{Mid})$ versus $H_1$: $\text{mean}(\text{Premium}) < \text{mean}(\text{Mid})$ at significance level $\alpha = 0.05$, testing average monthly orders per restaurant (rather than total category orders).
* **Result & Decision:** With sample means of **325.3695** (`test1_mean_a`) for Premium and **433.1409** (`test1_mean_b`) for Mid, the one-tailed Welch t-test gives $t = \mathbf{-6.6342}$ (`df = 414.6393`) and $p = \mathbf{0.0000}$ rounded to four decimal places (`test1_p_one_tail < 0.05`), so we **reject $H_0$** (`test1_reject_h0 = yes`) and refute the manager's claim that Premium restaurants achieve higher average orders per restaurant than Mid-tier ones.
* **Type I Error Meaning:** A Type I error here would mean concluding that Premium restaurants generate fewer average orders per restaurant than Mid-tier restaurants when Premium actually performs at least as well, causing the category team to wrongly deprioritize or under-invest in Premium listings.

### (d) Test 2: Pizza vs. Mughlai Popularity (`alpha = 0.05`)
* **Hypotheses & Decision:** Testing $H_0$: $\text{mean}(\text{Pizza}) \ge \text{mean}(\text{Mughlai})$ versus $H_1$: $\text{mean}(\text{Pizza}) < \text{mean}(\text{Mughlai})$ at $\alpha = 0.05$ yields sample means of **332.1134** (`test2_mean_a`) and **332.2267** (`test2_mean_b`), $t = \mathbf{-0.0053}$ (`df = 159.8311`), and $p = \mathbf{0.4979}$ (`test2_p_one_tail >= 0.05`), so we **fail to reject $H_0$** (`test2_reject_h0 = no`).
* **Interpretation & Type II Error Meaning:** Failing to reject $H_0$ only means our sample lacks sufficient statistical evidence to prove Pizza receives fewer average orders per restaurant than Mughlai—it is **not** proof that Pizza does at least as well as Mughlai, nor that the two cuisines are equal. A Type II error here would mean failing to detect that Pizza truly underperforms Mughlai on average, potentially leading the team to over-invest in Pizza listings based on the mistaken assumption that its demand matches Mughlai.

### (e) Correlation vs. Causation and Lurking Variables
* The price-tier order pattern reflects correlation rather than causation, because a lurking variable such as **city size or restaurant location density** (for example, higher concentration of Mid-tier restaurants in larger, high-demand Tier-1 cities like Mumbai and Delhi) could explain why Mid-tier listings receive more monthly orders without the price tier itself causing the higher demand.
