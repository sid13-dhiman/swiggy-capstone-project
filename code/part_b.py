"""Part B: diagnose and test, using the cleaned Tier-1 table from Part A."""
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT))  # so helpers.py in the project root can be imported
from helpers import drop_exact_duplicates, fmt, load_csv, welch_test
from part_a import RAW_FILE, TIER1, clean_city, clean_cuisine, price_tier

OUT = ROOT / "outputs"
ALPHA = 0.05


def load_clean_tier1():
    """Repeat Part A's cleaning rules and return the Tier-1 table."""
    df = drop_exact_duplicates(load_csv(RAW_FILE)).copy()
    df["city"] = df["city"].map(clean_city)
    df["cuisine"] = df["cuisine"].map(clean_cuisine)
    for column in ["rating", "price_for_two", "monthly_orders"]:
        df[column] = df[column].astype(float)

    # Take all medians from valid values before overwriting anything
    median_rating = df.loc[df["rating"] <= 5, "rating"].median()
    median_price = df.loc[df["price_for_two"] <= 3000, "price_for_two"].median()
    median_orders = df.loc[df["monthly_orders"] >= 0, "monthly_orders"].median()
    df.loc[df["rating"] > 5, "rating"] = median_rating
    df.loc[df["price_for_two"] > 3000, "price_for_two"] = median_price
    df.loc[df["monthly_orders"] < 0, "monthly_orders"] = median_orders
    df["rating"] = df["rating"].fillna(df["rating"].mean())

    tier1 = df[df["city"].isin(TIER1)].copy()
    tier1["price_tier"] = tier1["price_for_two"].map(price_tier)
    return tier1


def build_tables(df):
    cuisine = (
        df.groupby("cuisine", as_index=False)
        .agg(
            restaurants=("monthly_orders", "size"),
            total_orders=("monthly_orders", "sum"),
            mean_orders=("monthly_orders", "mean"),
            mean_rating=("rating", "mean"),
        )
        .sort_values("total_orders", ascending=False)
    )

    tier = (
        df.groupby("price_tier", as_index=False)
        .agg(
            restaurants=("monthly_orders", "size"),
            total_orders=("monthly_orders", "sum"),
            mean_orders=("monthly_orders", "mean"),
        )
        .sort_values("mean_orders", ascending=False)
    )

    keyed = df.assign(cell=df["cuisine"] + " | " + df["price_tier"])
    cell = (
        keyed.groupby("cell", as_index=False)
        .agg(
            restaurants=("monthly_orders", "size"),
            mean_orders=("monthly_orders", "mean"),
        )
        .query("restaurants >= 10")
        .sort_values("mean_orders", ascending=False)
    )
    return cuisine, tier, cell


def b1_results(cuisine, tier, cell):
    by_mean = cuisine.sort_values("mean_orders", ascending=False)
    tier_means = tier.set_index("price_tier")["mean_orders"]

    results = {
        "top_cuisine_by_total_orders": cuisine["cuisine"].iloc[0],
        "top_cuisine_total_orders": cuisine["total_orders"].iloc[0],
        "top_cuisine_by_mean_orders": by_mean["cuisine"].iloc[0],
        "top_cuisine_mean_orders": by_mean["mean_orders"].iloc[0],
        "top_price_tier_by_mean_orders": tier["price_tier"].iloc[0],
    }
    for name in ["Budget", "Mid", "Premium", "Luxe"]:
        results[f"mean_orders_{name}"] = tier_means[name]

    results["cells_with_10_or_more"] = len(cell)
    results["best_cell"] = cell["cell"].iloc[0]
    results["best_cell_mean_orders"] = cell["mean_orders"].iloc[0]
    return results


def b2_results(df):
    tests = [
        ("test1", "price_tier", "Premium", "Mid"),
        ("test2", "cuisine", "Pizza", "Mughlai"),
    ]
    results = {}
    for name, column, group_a, group_b in tests:
        a = df.loc[df[column] == group_a, "monthly_orders"]
        b = df.loc[df[column] == group_b, "monthly_orders"]
        mean_a, mean_b, t, dof, p = welch_test(a, b)
        results.update({
            f"{name}_mean_a": mean_a,
            f"{name}_mean_b": mean_b,
            f"{name}_t": t,
            f"{name}_df": dof,
            f"{name}_p_one_tail": p,
            f"{name}_reject_h0": "yes" if p < ALPHA else "no",
        })
    return results


def main():
    OUT.mkdir(exist_ok=True)
    df = load_clean_tier1()
    cuisine, tier, cell = build_tables(df)

    cuisine.to_csv(OUT / "part_b_cuisine_table.csv", index=False)
    tier.to_csv(OUT / "part_b_tier_table.csv", index=False)
    cell.to_csv(OUT / "part_b_cell_table.csv", index=False)

    results = b1_results(cuisine, tier, cell)
    results.update(b2_results(df))  # B.2 keys follow the B.1 keys

    # Same "key: value" format as Part A
    lines = [
        f"{key}: {value if isinstance(value, str) else fmt(value)}"
        for key, value in results.items()
    ]
    (OUT / "part_b_results.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()