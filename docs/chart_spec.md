Chart specification

Palette: Okabe-Ito (colour-blind friendly). No rainbow.

Which cuisines receive the greatest scores in Chart 1?
Because this is a comparison of a single measure across categories, the type and rule are sorted horizontal bar charts.
Axes: y = cuisine; x = investment score (weighted z-scores, no unit).
Zero is the baseline. Negative bars extend to the left and bar length encodes the score; a cut axis would result in a lie factor greater than 1.
The picks are labeled with text and are colored blue (#0072B2) for Biryani (stable), orange (#E69F00) for South Indian and Mughlai (conditional), and gray for everything else.

Cuisine	score
Biryani	0.8050
South Indian	0.3730
Mughlai	0.2326
Desserts	0.2063
Bakery	0.1634
North Indian	0.0914
Pizza	-0.1612
Healthy Bowls	-0.2448
Fast Food	-0.2628
Street Food	-0.2928
Chinese	-0.3842
Continental	-0.5259

Chart 2: Do restaurants with crowded cuisines receive more orders?
Type and rule: as this is a relationship between two numerical measures, it is called a scatter plot.
Axes: y = mean_orders (monthly orders per restaurant); x = restaurants (count).
Baseline: Although position encoding does not absolutely require it, both begin at zero to avoid exaggerated distances. It demonstrates correlation rather than causation.
Color: chart 1's pick status colors are the same.

Cuisine	restaurants	mean_orders
North Indian	192	508.3802
Fast Food	155	465.7677
Biryani	116	590.3534
South Indian	122	442.5410
Chinese	141	380.2979
Pizza	97	332.1134
Mughlai	75	332.2267
Desserts	96	219.3750
Street Food	72	282.4583
Bakery	70	242.1571
Continental	65	160.9846
Healthy Bowls	56	150.2679

Chart 3: For each restaurant, which price range receives the most orders?
Because this is a comparison across ordered categories, the type and rule are vertical bar charts.
Axes: y = average monthly orders per restaurant; x = price tier (Budget, Mid, Premium, Luxe).
Baseline: zero because the value is encoded in the bar height; cutting the axis would make the gaps (lie factor above 1) more noticeable.
Color: a single shade of blue, with saturation rising from Budget to Luxe to indicate price hierarchy.

Price tier	mean_orders
Budget	361.4941
Mid	433.1409
Premium	325.3695
Luxe	172.4222

Dashboard

Chart 1 spans the top as the decision view, with charts 2 and 3 side by side below. The three charts are arranged in a tiled arrangement such that nothing overlaps. Using restaurant-level data and designating tiers with less than ten restaurants as too small to compare, Chart 1 serves as the filter. Clicking on a cuisine highlights it in Chart 2 and limits Chart 3 to that cuisine. The reader is presented with a single cuisine option, which clears the selection and has "All cuisines" as the default.