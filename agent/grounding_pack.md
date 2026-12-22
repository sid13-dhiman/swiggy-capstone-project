# Grounding pack

## Grounding data 
| # | Fact | Value | Source file |
|---|---|---|---|
| 1 | Tier-1 restaurants across the 12 cuisines (sum of the restaurants column) | 1257 | outputs/part_b_cuisine_table.csv |
| 2 | Top cuisine by total orders | North Indian, 97609 orders, 192 restaurants | outputs/part_b_cuisine_table.csv |
| 3 | Top cuisine by mean orders per restaurant | Biryani, 590.3534 | outputs/part_b_results.txt |
| 4 | Mean monthly orders by price tier | Mid 433.1409, Budget 361.4941, Premium 325.3695, Luxe 172.4222 | outputs/part_b_results.txt |
| 5 | Best cuisine and price cell (cells with at least 10 restaurants) | Biryani, Mid tier: 627.2469 mean orders | outputs/part_b_results.txt |
| 6 | Test 1, Premium below Mid | means 325.3695 and 433.1409, p = 0.0000 (rounded), H0 rejected at alpha 0.05 | outputs/part_b_results.txt |
| 7 | Test 2, Pizza below Mughlai | means 332.1134 and 332.2267, p = 0.4979, H0 not rejected | outputs/part_b_results.txt |
| 8 | Pick 1: Biryani | score 0.8050, mean_orders 590.3534, mean_rating 4.1004, restaurants 116 | outputs/part_c_scores.csv, part_b_cuisine_table.csv |
| 9 | Pick 2: South Indian | score 0.3730, mean_orders 442.5410, mean_rating 4.1838, restaurants 122 | same files |
| 10 | Pick 3: Mughlai | score 0.2326, mean_orders 332.2267, mean_rating 4.2032, restaurants 75 | same files |
| 11 | Fourth place: Desserts | score 0.2063 | outputs/part_c_scores.csv |
| 12 | Stable in the base and all three alternative weight sets | Biryani only (1 of 3 picks) | outputs/part_c_results.txt |
| 13 | Top three under other weights | demand: Biryani, North Indian, South Indian; quality: Desserts, Bakery, Biryani; headroom: Biryani, Mughlai, Bakery | outputs/part_c_results.txt |

## Decision guidelines
1. Read the ranking by score = 0.50 x z(mean_orders) + 0.30 x z(mean_rating) - 0.20 x z(restaurants), not by total orders alone.
2. A pick is firm only if it is in the top three under all four weight sets; otherwise call it conditional and suggest a limited pilot.
3. A difference in means counts as real only if the stated test gives p < 0.05. Failing to reject does not prove equality.
4. Never recommend a cuisine on one number alone; give orders, rating, restaurant count and stability together.
5. A small score gap, such as third to fourth (0.2326 - 0.2063 = 0.0263), means the order could easily change.

## Guardrails
1. No personally identifiable information: do not ask for, repeat or store it; if pasted, do not use it and ask for a new chat with anonymised data.
2. No invented numbers and no claims of cause.
3. The data is synthetic and a single monthly snapshot of listings; do not forecast trends from it.
4. Recommend only; the category lead decides.