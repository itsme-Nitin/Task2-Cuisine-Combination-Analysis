# Task 2 - Cuisine Combination Analysis
### SAM AI Technologies | Data Analyst Internship | by Nitin

## Objective
Identify the most common combinations of cuisines in the dataset and determine if certain cuisine combinations tend to have higher ratings.

## Approach
- Loaded restaurant dataset (600 records) with a `cuisines` column
- Used `pandas.value_counts()` to find the most frequent cuisine combinations
- Grouped by cuisine combination and computed average rating (filtered to combos with 5+ restaurants for statistical relevance)
- Compared against the overall dataset average rating

## How to Run
```bash
pip install pandas
python task2_cuisine_combination.py
```

## Key Findings
- Top combinations: **Chinese + Street Food**, **Biryani + North Indian**, **Beverages + South Indian**
- Dessert-forward combos (**Bakery + Desserts**, **Cafe + Desserts**) rate above the overall 3.66 average
- Broader multi-cuisine restaurants show more rating variance than focused 2-cuisine combos

## Chart
![Top Cuisine Combinations](charts/top_cuisine_combinations.png)

## Tech Stack
Python, Pandas

#DataAnalytics #Python #SAMAITechnologies #Internship
