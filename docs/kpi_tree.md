# KPI tree: monthly orders across Tier-1 listings

All values come from `outputs/part_a_results.txt`.

## North Star
**Monthly orders across Tier-1 listings** (`total_monthly_orders`) = **480255**
Owner: Head of Growth

**North Star = listed restaurants × average orders per restaurant**
`tier1_rows × mean_monthly_orders` = 1257 × 382.0644 = 480254.9508 ≈ 480255
(the difference of 0.0492 is only rounding)

## Tree
- **North Star:** `total_monthly_orders` = 480255 (Head of Growth)
  - **Driver 1: listed restaurants**
    - Formula: `tier1_rows` = 1257
    - How it moves the North Star: at the same average, each extra listed restaurant adds its orders to the total.
    - Owner: Restaurant Onboarding Manager
  - **Driver 2: average orders per restaurant**
    - Formula: `mean_monthly_orders` = 382.0644
    - How it moves the North Star: at the same number of restaurants, a higher average raises the total in proportion.
    - Owner: Growth Marketing Manager
    - **Sub-driver: Mid price-tier share**
      - Formula: `tier_Mid / tier1_rows` = 582 / 1257 = 46.30%
      - How it moves the North Star: changing the price mix can change average orders per restaurant if demand differs between price tiers.
      - Owner: Category Manager

## Guardrails
| Guardrail | Formula and current value | How pushing the North Star could harm it | Owner |
|---|---|---|---|
| Average rating | `mean_rating_clean` = 4.0872 | Onboarding restaurants quickly or pushing order volume could lower food or delivery quality and so lower ratings. | Restaurant Quality Manager |
| Chain share | `chain_restaurants / tier1_rows` = 245 / 1257 = 19.49% | Favouring large chains for quick order growth could crowd out independent restaurants and raise dependence on chains. | Partnerships Manager |
| Blank-rating share (all cities, de-duplicated) | `blank_rating / rows_after_dedupe` = 109 / 1620 = 6.73% | Adding many new listings without collecting ratings could leave more restaurants unrated. | Ratings Product Manager |

## Type of analysis
This tree is **descriptive**: it shows how the current orders are made up (what happened), not what will happen or a proven cause; Part C adds the **prescriptive** step of recommending what should be done.