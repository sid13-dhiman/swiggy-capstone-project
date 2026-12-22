# Data dictionary

Defect counts are taken after removing 45 duplicate rows (1620 rows, all cities).

| Table | Column | Meaning | Unit or allowed values | Owning team | Data-quality risk |
|---|---|---|---|---|---|
| restaurants_raw | restaurant_id | Listing number | Positive whole number | Data Engineering | The raw file repeats IDs through 45 duplicate rows, so counting rows before de-duplication overstates listings. |
| restaurants_raw | restaurant_name | Name of the restaurant | Text | Restaurant Onboarding | Names are free text ending in a number, so they should not be used to identify outlets of the same brand or chain. |
| restaurants_raw | city | City of the listing | 12 cities after cleaning (8 Tier-1, 4 Tier-2) | Restaurant Onboarding | Inconsistent spelling: 24 distinct raw spellings for 12 cities, which would split one city's orders across several groups. |
| restaurants_raw | cuisine | Main cuisine | 12 cuisines after cleaning | Category Management | Inconsistent spelling: 21 distinct raw spellings for 12 cuisines (case, spaces and hyphens). |
| restaurants_raw | price_for_two | Typical price for two people | INR; values above 3000 are treated as impossible | Category Management | 13 impossible values above 3000, which would inflate average price and put listings in the wrong tier. |
| restaurants_raw | rating | Average customer rating | 0 to 5; may be blank | Ratings and Reviews | 109 blank values and 14 impossible values above 5; imputing them hides the true rating and narrows the spread. |
| restaurants_raw | rating_count | Number of ratings behind `rating` | Whole number of ratings | Ratings and Reviews | It ranges from 5 to 2604, so an unweighted mean rating gives a rating based on 5 reviews the same weight as one based on 2604. |
| restaurants_raw | monthly_orders | Orders received in one month | Whole number, 0 or more | Order Analytics | 13 negative values, which would reduce the order total. It also covers only one month, so it cannot show a trend or season. |
| restaurants_raw | is_chain | Whether the restaurant belongs to a chain | Yes or No (cleaned to 1 or 0) | Partnerships | 89 de-duplicated rows are not exactly `Yes` or `No` (`no`, `N`, `yes`, `Y`), which would distort the chain share if left unmapped. |