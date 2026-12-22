# Swiggy Capstone Project

## Setup and execution
Run these commands from the root folder of the repository:

```bash
pip install -r requirements.txt
python generate_data.py
python code/part_a.py
python code/part_b.py
python code/part_c.py
```

## Data fingerprint
Use these values to confirm that your generated data matches.

| Check on `restaurants_raw.csv` | Value |
|---|---|
| Number of rows | 1665 |
| Total of `monthly_orders` | 538485 |
| Total of `price_for_two` | 800700 |

## Cleaning decisions

| Step | Reason |
|---|---|
| Remove repeated rows, keeping the first | A repeat would inflate both restaurant and order counts. |
| Count defects after de-duplication, before fixing them | This shows the true extent of each problem. |
| Standardise city and cuisine names | Differences in case, spacing, hyphens or old city names would split one group into several. |
| Replace impossible values with the median | The rest of the row stays usable, and extreme values have little effect on the median. |
| Fill blank ratings with the mean | A missing rating is no reason to lose the restaurant's orders, and the average stays unchanged. |
| Keep only the eight Tier-1 cities | The decision applies to these cities alone, so Tier-2 rows are counted separately. |
| Group prices into four tiers | Bands are easier for the category team to compare and act on. |

## Order of calculations
1. The medians for rating, `price_for_two` and `monthly_orders` come from valid, non-blank values in the de-duplicated data.
2. Impossible values are then replaced.
3. `mean_rating_observed` is taken from the non-blank ratings.
4. Blank ratings are filled with that mean.
5. The Tier-1 filter is applied last. All earlier steps use every city.

## Results

| Metric | Value |
|---|---|
| raw_rows | 1665 |
| duplicate_rows | 45 |
| rows_after_dedupe | 1620 |
| blank_rating | 109 |
| impossible_rating | 14 |
| impossible_price | 13 |
| negative_orders | 13 |
| distinct_city_spellings_before | 24 |
| distinct_cuisine_spellings_before | 21 |
| distinct_city_after | 12 |
| distinct_cuisine_after | 12 |
| median_valid_rating | 4.1000 |
| median_valid_price | 370.0000 |
| median_valid_orders | 278.0000 |
| mean_rating_observed | 4.0911 |
| tier1_rows | 1257 |
| tier2_rows_excluded | 363 |
| chain_restaurants | 245 |
| tier_Budget | 427 |
| tier_Mid | 582 |
| tier_Premium | 203 |
| tier_Luxe | 45 |
| total_monthly_orders | 480255 |
| mean_monthly_orders | 382.0644 |
| mean_rating_clean | 4.0872 |

## AI help
An AI assistant (Claude) drafted the code in `code/`, this README and first drafts of the files in `docs/` and `agent/`.