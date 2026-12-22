# Verification log

## Claims from the guided reply
| # | Claim (from the reply) | Checked against (file and value) | Verdict |
|---|---|---|---|
| 1 | Biryani has the highest mean orders and the strongest score | part_b_cuisine_table.csv: mean_orders 590.3534 is the highest; part_c_scores.csv: score 0.8050 is first | Supported |
| 2 | Biryani stays in the top three under all four weighting methods | part_c_results.txt: stable_in_all_four is Biryani; it is in the top3_demand, top3_quality and top3_headroom lists | Supported |
| 3 | South Indian is conditional because its ranking changes under alternative weights | part_c_results.txt: it is in top3_demand but not in top3_quality or top3_headroom | Supported |
| 4 | Mughlai has the highest rating of the three picks and fewer restaurants | part_b_cuisine_table.csv: rating 4.2032 against 4.1838 and 4.1004; restaurants 75 against 122 and 116 | Supported |
| 5 | Mughlai's score is close to Desserts (0.2063) | part_c_scores.csv: 0.2326 − 0.2063 = 0.0263 | Supported |
| 6 | The ranking balances demand (50%), ratings (30%) and restaurant competition (20%) | part_c.py: weights are +0.50, +0.30 and −0.20 | Supported, but incomplete: it does not say that more restaurants lower the score |

## Defects found across the two replies
1. Baseline run: recommends Korean, Mexican and Pahari, none of which are among the 12 cuisines in part_b_cuisine_table.csv, so the project data cannot support the recommendation.
2. Baseline run: proposes a 45% / 35% / 20% investment split. The reply itself calls it illustrative, and no value in the project outputs supports it.
3. Guided run: gives the restaurant weight as "competition (20%)" without saying it is subtracted, so a reader could think more restaurants raise the score.

## Baseline versus guided
The grounding pack changed the recommendation from Korean, Mexican and Pahari, based on outside sources, to Biryani, South Indian and Mughlai, with figures that match the project outputs and a clear stable or conditional label for each. It did not change the basic limits, since both replies advise testing before a larger commitment and neither can show that investment will cause more orders. A person still needs to check the wording of the scoring method and make the final decision, because only one of the three picks is stable.