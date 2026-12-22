# Part C: Recommendation for the category lead

## (a) Recommended cuisines for more catalog investment

| Rank | Cuisine | mean_orders | mean_rating | restaurants | score |
|---|---|---|---|---|---|
| 1 | Biryani | 590.3534 | 4.1004 | 116 | 0.8050 |
| 2 | South Indian | 442.5410 | 4.1838 | 122 | 0.3730 |
| 3 | Mughlai | 332.2267 | 4.2032 | 75 | 0.2326 |

## (b) How stable the picks are

| Weight set | Top three |
|---|---|
| demand | Biryani; North Indian; South Indian |
| quality | Desserts; Bakery; Biryani |
| headroom | Biryani; Mughlai; Bakery |

Only Biryani is stable, appearing in the base top three and in all three alternative top threes. South Indian is not stable because it drops out under the quality and headroom weights. Mughlai is not stable because it appears in only one alternative set, headroom.

I recommend investing in Biryani with confidence, and treating South Indian and Mughlai as conditional: start with a limited pilot in each, and expand only if orders and ratings hold up over later months. South Indian depends on demand remaining the priority, while Mughlai depends on room for new listings being the priority.

## (c) Gap between third and fourth
Mughlai (0.2326) is only 0.2326 − 0.2063 = 0.0263 ahead of fourth-placed Desserts (0.2063), so the third pick is a marginal choice that a small change in the data or weights could reverse.

## (d) Caveat and limitation
- Caveat: the score rests on associations, so it does not show that adding more restaurants in these cuisines will cause more orders.
- Limitation: the data is a single monthly snapshot of listings, so it cannot show trends, seasonal demand or whether these results will persist.