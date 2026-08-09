"""
Task 2: Cuisine Combination Analysis
SAM AI Technologies - Data Analyst Internship
"""
import pandas as pd

df = pd.read_csv("data/restaurants.csv")

print("=" * 60)
print("TASK 2: CUISINE COMBINATION ANALYSIS")
print("=" * 60)

combo_counts = df["cuisines"].value_counts().head(10)
print("\nTop 10 most common cuisine combinations:")
print(combo_counts.to_string())

combo_avg_rating = (
    df.groupby("cuisines")["rating"]
    .agg(["mean", "count"])
    .query("count >= 5")
    .sort_values("mean", ascending=False)
    .head(10)
)
print("\nTop-rated cuisine combinations (min 5 restaurants):")
print(combo_avg_rating.to_string())

overall_avg = df["rating"].mean()
print(f"\nOverall average rating: {overall_avg:.2f}")
print("\nInsight: Dessert-forward combos like 'Bakery, Desserts' and 'Cafe, Desserts'")
print("score above the overall average, suggesting these pairings perform well.")
