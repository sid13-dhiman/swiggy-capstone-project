"""Part A: load, clean and summarise the Swiggy restaurant data."""

# sys lets us add the project folder to Python's import search path.
import sys
# Path builds file paths that work on Windows, Mac and Linux.
from pathlib import Path

# pandas is the library that holds and processes the table.
import pandas as pd

# Project root: __file__ is code/part_a.py, so parents[1] is one level above code/.
ROOT = Path(__file__).resolve().parents[1]
# Put the root on the search path so that helpers.py can be imported.
sys.path.insert(0, str(ROOT))

# Ready-made functions from helpers.py: read a CSV, count distinct values,
# drop duplicate rows, and format a number for the results file.
from helpers import count_distinct, drop_exact_duplicates, fmt, load_csv

# The raw file created by generate_data.py.
RAW_FILE = ROOT / "data" / "restaurants_raw.csv"
# Alternative city names (lower case) mapped to the official spelling.
CITY_SYNONYMS = {
    "bangalore": "Bengaluru",   # old name of Bengaluru
    "new delhi": "Delhi",       # treated as the same market as Delhi
    "bombay": "Mumbai",         # old name of Mumbai
    "calcutta": "Kolkata",      # old name of Kolkata
    "madras": "Chennai",        # old name of Chennai
}
# The eight Tier-1 cities that are in scope.
TIER1 = ["Mumbai", "Delhi", "Bengaluru", "Hyderabad",
         "Chennai", "Kolkata", "Pune", "Ahmedabad"]


def clean_city(value):
    """Return the standard spelling of one city name."""
    # A blank cell has no text to clean, so return it unchanged.
    if pd.isna(value):
        return value
    # Remove outer spaces and lower-case, so " DELHI " and "delhi" match.
    key = str(value).strip().lower()
    # Use the synonym if there is one, otherwise capitalise each word.
    return CITY_SYNONYMS.get(key, key.title())


def clean_cuisine(value):
    """Return the standard spelling of one cuisine name."""
    # Leave blank cells unchanged.
    if pd.isna(value):
        return value
    # Strip spaces, lower-case, and turn hyphens into spaces.
    text = str(value).strip().lower().replace("-", " ")
    # Split the joined word "fastfood" into "fast food".
    text = text.replace("fastfood", "fast food")
    # Capitalise each word, for example "Fast Food".
    return text.title()


def clean_is_chain(value):
    """Convert a yes/no style answer into 1 or 0."""
    # str() also handles numbers and blanks; "yes" or "y" means a chain.
    if str(value).strip().lower() in ("yes", "y"):
        return 1
    # Everything else, including blanks, is not a chain.
    return 0


def price_tier(price):
    """Return the price band for one cleaned price_for_two value."""
    # A blank price must not fall through into the most expensive band.
    if pd.isna(price):
        return None
    # Below 300 is Budget.
    if price < 300:
        return "Budget"
    # From 300 up to (not including) 600 is Mid.
    if price < 600:
        return "Mid"
    # From 600 up to (not including) 1000 is Premium.
    if price < 1000:
        return "Premium"
    # 1000 or more is Luxe.
    return "Luxe"


def main():
    """Apply the seven pinned rules in order and write the results file."""
    # A dictionary keeps insertion order, so keys are written in the order added.
    results = {}

    # Create outputs/ if it does not exist yet.
    (ROOT / "outputs").mkdir(exist_ok=True)

    # Load the raw table; row order is exactly as in the file.
    raw = load_csv(RAW_FILE)

    # --- Fingerprint: proves we are using the reference data (raw, uncleaned) ---
    fingerprint = [
        # Number of rows, duplicates included.
        f"restaurants_raw.csv rows = {len(raw)}",
        # Total of the raw order column, negative values included.
        f"sum of monthly_orders = {int(raw['monthly_orders'].sum())}",
        # Total of the raw price column, mistyped values included.
        f"sum of price_for_two = {int(raw['price_for_two'].sum())}",
    ]
    # Save the three lines, one per line.
    (ROOT / "outputs" / "fingerprint.txt").write_text(
        "\n".join(fingerprint) + "\n", encoding="utf-8")
    # Show them on screen as well.
    print("\n".join(fingerprint))

    # len() of a table is its number of rows.
    results["raw_rows"] = len(raw)

    # --- Rule 1: exact duplicates ---
    # Drop rows identical in every column, keeping the first occurrence.
    df = drop_exact_duplicates(raw).copy()
    # Rows removed = rows before minus rows after.
    results["duplicate_rows"] = len(raw) - len(df)
    # Rows that remain.
    results["rows_after_dedupe"] = len(df)

    # --- Rule 2: count defects before changing any value ---
    # isna() marks blanks as True, and sum() counts the Trues.
    results["blank_rating"] = df["rating"].isna().sum()
    # A rating above 5 is impossible.
    results["impossible_rating"] = (df["rating"] > 5).sum()
    # A price for two above 3000 breaks the pinned limit.
    results["impossible_price"] = (df["price_for_two"] > 3000).sum()
    # An order count cannot be negative.
    results["negative_orders"] = (df["monthly_orders"] < 0).sum()
    # Count the different raw spellings of city, ignoring blanks.
    results["distinct_city_spellings_before"] = count_distinct(df["city"].dropna())
    # The same for cuisine.
    results["distinct_cuisine_spellings_before"] = count_distinct(df["cuisine"].dropna())

    # --- Rule 3: standardise text ---
    # map() runs the function on every cell of the column.
    df["city"] = df["city"].map(clean_city)
    # Standardise cuisine names.
    df["cuisine"] = df["cuisine"].map(clean_cuisine)
    # Turn chain answers into 1 or 0.
    df["is_chain"] = df["is_chain"].map(clean_is_chain)
    # Count the cities after cleaning.
    results["distinct_city_after"] = count_distinct(df["city"].dropna())
    # Count the cuisines after cleaning.
    results["distinct_cuisine_after"] = count_distinct(df["cuisine"].dropna())
    # Stop if cleaning did not give exactly 12 cities.
    assert results["distinct_city_after"] == 12, sorted(df["city"].dropna().unique())
    # Stop if cleaning did not give exactly 12 cuisines.
    assert results["distinct_cuisine_after"] == 12, sorted(df["cuisine"].dropna().unique())

    # --- Rule 4: replace impossible values ---
    # Use decimal columns so that a median such as 250.5 can be stored.
    for column in ["rating", "price_for_two", "monthly_orders"]:
        df[column] = df[column].astype(float)
    # Mark the bad cells (a blank compares as False, so it is not marked).
    bad_rating = df["rating"] > 5
    bad_price = df["price_for_two"] > 3000
    bad_orders = df["monthly_orders"] < 0
    # All medians come first, from valid values only; median() skips blanks.
    median_rating = df.loc[df["rating"] <= 5, "rating"].median()
    median_price = df.loc[df["price_for_two"] <= 3000, "price_for_two"].median()
    median_orders = df.loc[df["monthly_orders"] >= 0, "monthly_orders"].median()
    # Only now overwrite the bad cells; loc[rows, column] selects them.
    df.loc[bad_rating, "rating"] = median_rating
    df.loc[bad_price, "price_for_two"] = median_price
    df.loc[bad_orders, "monthly_orders"] = median_orders

    # --- Rule 5: fill blank ratings ---
    # mean() skips blanks: this is after rule 4 and before filling.
    mean_observed = df["rating"].mean()
    # fillna() writes that mean into the blank cells only.
    df["rating"] = df["rating"].fillna(mean_observed)

    # --- Rule 6: keep Tier-1 cities only ---
    # isin() is True for rows whose city is in the TIER1 list.
    tier1 = df[df["city"].isin(TIER1)].copy()

    # --- Rule 7: price tier ---
    # Give every Tier-1 row its price band.
    tier1["price_tier"] = tier1["price_for_two"].map(price_tier)

    # --- Remaining results, added in the required key order ---
    results["median_valid_rating"] = median_rating
    results["median_valid_price"] = median_price
    results["median_valid_orders"] = median_orders
    results["mean_rating_observed"] = mean_observed
    # Rows in scope.
    results["tier1_rows"] = len(tier1)
    # Rows left out: de-duplicated rows minus Tier-1 rows.
    results["tier2_rows_excluded"] = len(df) - len(tier1)
    # is_chain is 0 or 1, so its sum is the number of chains.
    results["chain_restaurants"] = tier1["is_chain"].sum()
    # Count the rows in each band, in the required order.
    for tier in ["Budget", "Mid", "Premium", "Luxe"]:
        results[f"tier_{tier}"] = (tier1["price_tier"] == tier).sum()
    # Total orders across Tier-1 rows.
    results["total_monthly_orders"] = int(tier1["monthly_orders"].sum())
    # Average orders per Tier-1 row.
    results["mean_monthly_orders"] = tier1["monthly_orders"].mean()
    # Average rating after all cleaning.
    results["mean_rating_clean"] = tier1["rating"].mean()

    # --- Save ---
    # Build one "key: value" line per result.
    lines = [f"{key}: {fmt(value)}" for key, value in results.items()]
    # Join the lines with newlines and write the text file.
    (ROOT / "outputs" / "part_a_results.txt").write_text(
        "\n".join(lines) + "\n", encoding="utf-8")
    # Also show the results on screen.
    print("\n".join(lines))


# Run main() only when this file is executed directly, not when it is imported.
if __name__ == "__main__":
    main()