# Swiggy Restaurant Catalog Decision Pack (BITSoM-BA-2603 Capstone)

## Project Overview
This repository contains the complete, reproducible analytical Decision Pack for Swiggy's Tier-1 restaurant catalog strategy. All analyses are performed on a **synthetic dataset** generated for this capstone project and do not represent actual Swiggy company records. It cleans raw listing extracts, tests category and price-tier hypotheses, scores all 12 cuisines for catalog investment, and provides a grounded AI insight assistant specification, chart specifications, and an executive memo.

## Dataset Fingerprint
Running `python3 generate_data.py` generates `data/restaurants_raw.csv` (excluded from Git via `.gitignore`) with the exact reference fingerprint:

```text
restaurants_raw.csv rows = 1665
sum of monthly_orders = 538485
sum of price_for_two = 800700
```

## How to Run (Run Order)
Install the pinned dependencies (`pip install -r requirements.txt`) and execute all scripts from the **repository root** in the following exact order:

1. `python3 generate_data.py` — Generates `data/restaurants_raw.csv`.
2. `python3 code/part_a.py` — Cleans the dataset and writes `outputs/fingerprint.txt` and `outputs/part_a_results.txt`.
3. `python3 code/part_b.py` — Generates cuisine, price-tier, and cell summary tables plus Welch t-test results in `outputs/part_b_results.txt`.
4. `python3 code/part_c.py` — Computes z-score investment rankings and weight sensitivity checks in `outputs/part_c_scores.csv` and `outputs/part_c_results.txt`.

## Pinned Cleaning Rules Rationale (Part A)
1. **Drop Exact Duplicates First:** Exact duplicate rows (`45` rows) are removed while keeping the first occurrence so duplicated listings do not inflate restaurant counts or order totals.
2. **Count Defects Before Replacement:** Missing values, impossible values, and spelling variants are counted after deduplication and before replacement to establish an accurate audit trail of raw data quality.
3. **Standardise Text Categories:** City synonyms (`Bangalore` -> `Bengaluru`, `Bombay` -> `Mumbai`, etc.), cuisine formatting (`Fastfood` -> `Fast Food`, hyphen removal), and chain flags (`yes`/`Y` -> `1`, `no`/`N` -> `0`) are standardized so identical categories are not split across groups.
4. **Replace Impossible Values with Valid Medians:** Impossible ratings (`> 5`), prices (`> INR 3000`), and negative orders (`< 0`) are replaced with medians computed on valid de-duplicated rows **before** any replacement occurs so extreme errors do not skew central tendency.
5. **Impute Blank Ratings with Observed Mean:** Blank ratings (`109` rows) are filled using the mean of non-blank ratings computed **after** step 4 and **before** filling, preserving sample size without distorting the average rating.
6. **Filter to Tier-1 Scope:** Rows from the four Tier-2 cities (`363` rows) are excluded after cleaning so all downstream metrics reflect only the eight in-scope Tier-1 markets (`1257` rows).
7. **Assign Price Tiers:** Cleaned `price_for_two` values are binned into `Budget` (`< INR 300`), `Mid` (`INR 300–599`), `Premium` (`INR 600–999`), and `Luxe` (`>= INR 1000`) to evaluate price-segment demand consistently.

## Repository Structure
* `generate_data.py` & `helpers.py` — Provided data generator and statistical helper module (committed verbatim).
* `code/` — Analysis scripts (`part_a.py`, `part_b.py`, `part_c.py`).
* `outputs/` — Generated fingerprint, results text files, and summary CSV tables.
* `docs/` — KPI tree, data dictionary, Part B & C findings, chart specifications, and executive memo.
* `agent/` — AI assistant specification, grounding pack, baseline and guided chat transcripts, and verification log.

## AI Assistant Usage Note
An AI assistant was used to draft and debug the Python code in `code/part_a.py`, `code/part_b.py`, and `code/part_c.py`. All code has been run, verified, and checked against the generated outputs.
