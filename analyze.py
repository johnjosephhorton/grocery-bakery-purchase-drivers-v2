"""Analyze bakery pastry preferences and generate a report."""

import ast
import csv
from collections import Counter

# Load results
rows = []
with open("results.csv", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        rows.append(row)

# Parse selections
all_factors = []
by_income = {"low": [], "moderate": [], "high": []}
by_age_group = {"18-29": [], "30-44": [], "45+": []}

for row in rows:
    selections = ast.literal_eval(row["answer.top3_bakery_factors"])
    all_factors.extend(selections)
    income = row["agent.income"]
    by_income[income].extend(selections)
    age = int(row["agent.age"])
    if age < 30:
        by_age_group["18-29"].extend(selections)
    elif age < 45:
        by_age_group["30-44"].extend(selections)
    else:
        by_age_group["45+"].extend(selections)

# Overall counts
overall = Counter(all_factors)
total_selections = sum(overall.values())  # 75 (25 agents x 3)

print("=" * 70)
print("OVERALL FACTOR FREQUENCY (n=25 respondents, 75 total selections)")
print("=" * 70)
print(f"{'Factor':<55} {'Count':>5} {'%':>6}")
print("-" * 70)
for factor, count in overall.most_common():
    pct = count / len(rows) * 100
    print(f"{factor:<55} {count:>5} {pct:>5.0f}%")

print()

# By income
for income_level in ["low", "moderate", "high"]:
    n_agents = sum(1 for r in rows if r["agent.income"] == income_level)
    c = Counter(by_income[income_level])
    print(f"--- {income_level.upper()} INCOME (n={n_agents}) ---")
    for factor, count in c.most_common(5):
        pct = count / n_agents * 100
        print(f"  {factor:<53} {count:>3} ({pct:.0f}%)")
    print()

# By age group
for age_group in ["18-29", "30-44", "45+"]:
    n_agents = sum(1 for r in rows
                   if (int(r["agent.age"]) < 30 and age_group == "18-29")
                   or (30 <= int(r["agent.age"]) < 45 and age_group == "30-44")
                   or (int(r["agent.age"]) >= 45 and age_group == "45+"))
    c = Counter(by_age_group[age_group])
    print(f"--- AGE GROUP {age_group} (n={n_agents}) ---")
    for factor, count in c.most_common(5):
        pct = count / n_agents * 100
        print(f"  {factor:<53} {count:>3} ({pct:.0f}%)")
    print()
