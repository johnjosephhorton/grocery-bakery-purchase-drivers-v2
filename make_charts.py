"""Generate charts for the bakery pastry preferences report."""

import ast
import csv
from collections import Counter

import matplotlib.pyplot as plt
import numpy as np

# Colors from report reference
STEEL_BLUE = "#4C78A8"
CORAL_RED = "#E45756"
TEAL = "#72B7B2"
ORANGE = "#F58518"
GRAY = "#BAB0AC"

# Load results
rows = []
with open("results.csv", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        rows.append(row)

n_agents = len(rows)
all_factors = []
by_income = {"Low": [], "Moderate": [], "High": []}
income_map = {"low": "Low", "moderate": "Moderate", "high": "High"}

for row in rows:
    selections = ast.literal_eval(row["answer.top3_bakery_factors"])
    all_factors.extend(selections)
    income = income_map[row["agent.income"]]
    by_income[income].extend(selections)

overall = Counter(all_factors)

# Shorten labels
label_map = {
    "Does not contain Artificial Colors and or Preservatives": "No Artificial Colors/\nPreservatives",
    "Hand-crafted, made in small batches": "Hand-crafted /\nSmall Batches",
    "Appearance": "Appearance",
    "Price": "Price",
    "Amount/Size": "Amount / Size",
    "Health Claims": "Health Claims",
    "Packaging Style": "Packaging Style",
    "Product Name": "Product Name",
    "Other": "Other",
}

# --- Chart 1: Overall bar chart ---
factors_sorted = overall.most_common()
labels = [label_map.get(f, f) for f, _ in factors_sorted]
counts = [c for _, c in factors_sorted]
pcts = [c / n_agents * 100 for c in counts]

fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.barh(range(len(labels)), pcts, color=STEEL_BLUE, edgecolor="white", height=0.6)
ax.set_yticks(range(len(labels)))
ax.set_yticklabels(labels, fontsize=11)
ax.invert_yaxis()
ax.set_xlabel("% of Respondents Selecting Factor (n=25)", fontsize=12)
ax.set_title("Top Factors in Grocery Bakery Purchase Decisions", fontsize=14, fontweight="bold", pad=15)
ax.set_xlim(0, 100)

for bar, pct, count in zip(bars, pcts, counts):
    ax.text(bar.get_width() + 1.5, bar.get_y() + bar.get_height() / 2,
            f"{pct:.0f}% ({count})", va="center", fontsize=10, color="#333")

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
plt.tight_layout()
plt.savefig("overall_factors.png", dpi=150, bbox_inches="tight")
plt.close()
print("Saved overall_factors.png")

# --- Chart 2: By income level ---
income_levels = ["Low", "Moderate", "High"]
income_n = {lvl: sum(1 for r in rows if income_map[r["agent.income"]] == lvl) for lvl in income_levels}

# Top 5 factors overall
top5_factors = [f for f, _ in factors_sorted[:5]]
top5_labels = [label_map.get(f, f).replace("\n", " ") for f in top5_factors]

fig, ax = plt.subplots(figsize=(10, 6))
x = np.arange(len(top5_factors))
width = 0.25
colors = [CORAL_RED, TEAL, ORANGE]

for i, income_lvl in enumerate(income_levels):
    c = Counter(by_income[income_lvl])
    n = income_n[income_lvl]
    vals = [c.get(f, 0) / n * 100 for f in top5_factors]
    bars = ax.bar(x + i * width, vals, width, label=f"{income_lvl} (n={n})",
                  color=colors[i], edgecolor="white")

ax.set_ylabel("% of Segment Selecting Factor", fontsize=12)
ax.set_title("Top 5 Factors by Income Level", fontsize=14, fontweight="bold", pad=15)
ax.set_xticks(x + width)
ax.set_xticklabels(top5_labels, fontsize=9.5, ha="center")
ax.legend(fontsize=10)
ax.set_ylim(0, 115)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
plt.tight_layout()
plt.savefig("factors_by_income.png", dpi=150, bbox_inches="tight")
plt.close()
print("Saved factors_by_income.png")

# --- Chart 3: By age group ---
age_groups = {"18-29": [], "30-44": [], "45+": []}
for row in rows:
    age = int(row["agent.age"])
    selections = ast.literal_eval(row["answer.top3_bakery_factors"])
    if age < 30:
        age_groups["18-29"].extend(selections)
    elif age < 45:
        age_groups["30-44"].extend(selections)
    else:
        age_groups["45+"].extend(selections)

age_n = {
    "18-29": sum(1 for r in rows if int(r["agent.age"]) < 30),
    "30-44": sum(1 for r in rows if 30 <= int(r["agent.age"]) < 45),
    "45+": sum(1 for r in rows if int(r["agent.age"]) >= 45),
}

fig, ax = plt.subplots(figsize=(10, 6))
age_order = ["18-29", "30-44", "45+"]
colors_age = [STEEL_BLUE, TEAL, ORANGE]

for i, ag in enumerate(age_order):
    c = Counter(age_groups[ag])
    n = age_n[ag]
    vals = [c.get(f, 0) / n * 100 for f in top5_factors]
    bars = ax.bar(x + i * width, vals, width, label=f"{ag} (n={n})",
                  color=colors_age[i], edgecolor="white")

ax.set_ylabel("% of Segment Selecting Factor", fontsize=12)
ax.set_title("Top 5 Factors by Age Group", fontsize=14, fontweight="bold", pad=15)
ax.set_xticks(x + width)
ax.set_xticklabels(top5_labels, fontsize=9.5, ha="center")
ax.legend(fontsize=10)
ax.set_ylim(0, 115)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
plt.tight_layout()
plt.savefig("factors_by_age.png", dpi=150, bbox_inches="tight")
plt.close()
print("Saved factors_by_age.png")
