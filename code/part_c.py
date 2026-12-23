"""Part C: score the cuisines and test how stable the top three picks are."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT))
from helpers import fmt
from part_b import build_tables, load_clean_tier1

OUT = ROOT / "outputs"
COLUMNS = ["mean_orders", "mean_rating", "restaurants"]
# (w_mean_orders, w_mean_rating, w_restaurants)
BASE = (0.50, 0.30, -0.20)
ALTERNATIVES = {
    "demand": (0.70, 0.20, -0.10),
    "quality": (0.30, 0.50, -0.20),
    "headroom": (0.40, 0.20, -0.40),
}


def score_table(cuisine, weights):
    """Return the z-scores and weighted score, best cuisine first."""
    table = cuisine[["cuisine"]].copy()
    for column in COLUMNS:
        values = cuisine[column]
        table[f"z_{column}"] = (values - values.mean()) / values.std()

    w_orders, w_rating, w_restaurants = weights
    # The restaurant weight is already negative, so all three terms are added
    table["score"] = (
        w_orders * table["z_mean_orders"]
        + w_rating * table["z_mean_rating"]
        + w_restaurants * table["z_restaurants"]
    )
    return table.sort_values("score", ascending=False)


def top_three(table):
    return table["cuisine"].head(3).tolist()


def main():
    OUT.mkdir(exist_ok=True)
    # Full-precision cuisine table, built in memory (not read from the CSV)
    cuisine = build_tables(load_clean_tier1())[0]

    base = score_table(cuisine, BASE)
    base.to_csv(OUT / "part_c_scores.csv", index=False, float_format="%.4f")

    picks = top_three(base)
    alternatives = {
        name: top_three(score_table(cuisine, weights))
        for name, weights in ALTERNATIVES.items()
    }
    # Keep base-rank order; a pick must appear in every alternative top three
    stable = [p for p in picks if all(p in top for top in alternatives.values())]

    results = {}
    for i, name in enumerate(picks, start=1):
        results[f"pick_{i}"] = name
    for i, score in enumerate(base["score"].head(3), start=1):
        results[f"pick_{i}_score"] = score
    for name, top in alternatives.items():
        results[f"top3_{name}"] = "; ".join(top)
    results["stable_in_all_four"] = "; ".join(stable) or "none"
    results["count_stable_in_all_four"] = len(stable)

    lines = [
        f"{key}: {value if isinstance(value, str) else fmt(value)}"
        for key, value in results.items()
    ]
    (OUT / "part_c_results.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()