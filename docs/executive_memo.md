# Executive Memo — Tier-1 Catalog Investment Priorities

**To:** Category Lead, Swiggy  
**From:** Junior Business Analyst, Category Analytics  
**Subject:** Top Three Cuisines for Tier-1 Restaurant Onboarding Investment  

### Problem
Swiggy's Tier-1 restaurant catalog generates **480255** monthly orders across **1257** restaurant listings, yet leadership lacks a defensible rule for which cuisines deserve new onboarding investment. Relying on total cuisine orders favors crowded categories like North Indian (**97609** total orders) rather than identifying where per-restaurant demand and competitive headroom are strongest.

### Challenge
Raw catalog extracts contained data defects—including **45** duplicate rows, **109** blank ratings, and **13** prices inflated above INR 3000—alongside **363** out-of-scope Tier-2 records that would distort rankings if uncleaned. Statistically, hypothesis testing provides evidence that Premium restaurants (INR 600 to INR 999) receive fewer average monthly orders per restaurant than Mid-tier listings (INR 300 to INR 599) (**325.3695** vs. **433.1409**, $p = 0.0000$ rounded to four decimal places). Furthermore, high historical order averages reflect observational correlation from a single monthly snapshot—**cause unknown** for future listings—and rankings shift depending on strategic weights.

### Resolution
We recommend prioritizing three cuisines based on our composite investment score (`0.50 * z_mean_orders + 0.30 * z_mean_rating - 0.20 * z_restaurants`):
1. **Biryani (Score: 0.8050):** Most robust candidate across tested weights; leads per-listing demand (**590.3534** mean orders across **116** listings) and ranks top three across all four weight scenarios.
2. **South Indian (Score: 0.3730):** Conditional recommendation based on demand (**442.5410** mean orders, **4.1838** rating).
3. **Mughlai (Score: 0.2326):** Conditional recommendation based on potential catalog headroom (**332.2267** mean orders, **75** listings).

**Caveat:** Mughlai leads fourth-place Desserts (**0.2063**) by only **0.0263** points; if customer rating is weighted higher, Desserts ranks first and overtakes Mughlai.  
**Next Step:** Category Operations Lead to launch a targeted Tier-1 onboarding pilot for Biryani and Mughlai listings by **15 February 2027**.
