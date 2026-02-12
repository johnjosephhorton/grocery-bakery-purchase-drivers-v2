# Grocery Bakery Purchase Drivers: What Matters Most to Shoppers?

*Generated: 2026-02-12*

## Executive Summary

This study surveyed 25 AI-simulated grocery shoppers to identify the top 3 factors driving their purchase decisions for cookies, pies, and cakes from the bakery section of a grocery store. Each respondent selected exactly 3 factors from a list of 9 options.

**Key quantified findings:**

- **Appearance** was the #1 factor, selected by 68% of respondents (17/25).
- **Hand-crafted / small batches** and **No artificial colors/preservatives** tied for #2, each selected by 64% (16/25).
- **Price** was selected by 48% (12/25), making it the 4th most important factor overall.
- **Product Name** (4%) and **Other** (0%) were virtually never selected.
- Income level sharply differentiated priorities: 100% of low-income shoppers selected Price, while 100% of high-income shoppers selected Appearance and Hand-crafted.

**Bottom line:** Shoppers primarily buy bakery items based on visual appeal, artisanal quality, and clean ingredients — not price alone. But price sensitivity varies dramatically by income segment.

---

## Study Design

**Research question:** What are the most important factors consumers consider when purchasing baked goods (cookies, pies, cakes) from the bakery section of a grocery store?

**Survey instrument:** A single `QuestionCheckBox` requiring exactly 3 selections from 9 options:

1. Appearance
2. Amount/Size
3. Price
4. Hand-crafted, made in small batches
5. Does not contain Artificial Colors and or Preservatives
6. Packaging Style
7. Product Name
8. Health Claims
9. Other

**Respondents:** 25 AI agents with diverse personas spanning:

| Dimension | Range |
|-----------|-------|
| Age | 19–70 years |
| Household size | 1–5 people |
| Income level | Low (n=8), Moderate (n=11), High (n=6) |
| Lifestyles | Students, parents, retirees, fitness enthusiasts, vegans, keto dieters, gluten-free shoppers, event planners, office managers, environmentally conscious consumers |

**Model:** gpt-4o (2024-08-06) via Expected Parrot

---

## Methodology

Each agent was presented the checkbox question and asked to select exactly 3 factors (`min_selections=3`, `max_selections=3`). Agents responded in character based on their assigned persona traits. Responses were parsed into factor frequencies and cross-tabulated by income level and age group.

Since each respondent selected exactly 3 of 9 options, the expected baseline selection rate under random choice would be 33% (3/9). Factors selected well above this threshold indicate genuine preference; factors well below indicate low importance.

---

## Results

### Overall Factor Frequency

![Overall factor frequency](overall_factors.png)

| Factor | Count | % of Respondents |
|--------|------:|----------------:|
| Appearance | 17 | 68% |
| Hand-crafted, made in small batches | 16 | 64% |
| Does not contain Artificial Colors and or Preservatives | 16 | 64% |
| Price | 12 | 48% |
| Amount/Size | 5 | 20% |
| Health Claims | 5 | 20% |
| Packaging Style | 3 | 12% |
| Product Name | 1 | 4% |
| Other | 0 | 0% |

### Factors by Income Level

![Factors by income level](factors_by_income.png)

| Factor | Low (n=8) | Moderate (n=11) | High (n=6) |
|--------|----------:|----------------:|-----------:|
| Appearance | 62% | 55% | 100% |
| Hand-crafted, small batches | 12% | 82% | 100% |
| No Artificial Colors/Preservatives | 50% | 73% | 67% |
| Price | 100% | 36% | 0% |
| Amount/Size | 62% | 0% | 0% |

### Factors by Age Group

![Factors by age group](factors_by_age.png)

| Factor | 18–29 (n=7) | 30–44 (n=11) | 45+ (n=7) |
|--------|------------:|-------------:|----------:|
| Appearance | 57% | 64% | 86% |
| Hand-crafted, small batches | 57% | 73% | 57% |
| No Artificial Colors/Preservatives | 57% | 73% | 57% |
| Price | 57% | 45% | 43% |
| Amount/Size | 29% | 9% | 29% |

---

## Key Findings

**Visual appeal is the single strongest universal driver.** Appearance was selected by 68% of all respondents, making it the most frequently cited factor. It was chosen across every demographic segment — from budget-conscious students to premium-seeking executives. This confirms that in the bakery aisle, products sell with their eyes first: attractive frosting, golden-brown crusts, and appealing displays are not optional.

**Clean-label and artisanal positioning are nearly as important as looks.** Both "Hand-crafted, made in small batches" (64%) and "Does not contain Artificial Colors and or Preservatives" (64%) tied for second place. These factors were especially dominant among moderate-income (82% and 73% respectively) and high-income (100% and 67%) shoppers. This signals strong demand for bakery items that communicate authenticity and ingredient transparency — a finding consistent with the broader clean-label movement in food retail.

**Price matters — but primarily for low-income shoppers.** While 48% of all respondents selected Price, this average masks a stark income divide: 100% of low-income agents chose Price as a top-3 factor, compared to just 36% of moderate-income and 0% of high-income respondents. Similarly, Amount/Size was selected by 62% of low-income shoppers but virtually no one else. For budget-constrained households, value per dollar dominates the decision; for others, it barely registers.

**Health Claims and Packaging Style are niche concerns.** Health Claims were selected by only 20% of respondents overall, concentrated among health-conscious personas (diabetics, fitness enthusiasts, vegan/gluten-free shoppers). Packaging Style (12%) appealed primarily to presentation-focused professionals like event planners and executives. These are real segments but minority positions.

**Product Name and Other are non-factors.** Product Name was chosen by only 1 of 25 respondents (the immigrant shopper seeking familiar brands), and no one selected "Other." Brand recognition at the bakery counter appears far less important than it is in packaged goods aisles, likely because in-store bakery items are often unbranded or store-branded.

**Age effects are modest compared to income effects.** While older respondents (45+) showed the highest Appearance preference (86%) and younger respondents showed modestly higher Price sensitivity (57%), the income-based segmentation was far more pronounced and actionable than age-based differences. The 30–44 age group showed the strongest orientation toward clean ingredients (73%) and artisanal production (73%), reflecting parents' focus on what they feed their families.

---

## Limitations

1. **Simulated respondents.** All 25 "shoppers" are AI-generated personas, not real consumers. Their responses reflect plausible reasoning given their assigned traits, but may not capture the full complexity of real purchase behavior.
2. **Small sample size.** With 25 agents, subgroup analyses (e.g., n=6 for high-income) have wide margins of uncertainty. The findings suggest patterns but should not be treated as statistically significant.
3. **Forced choice of exactly 3.** Requiring exactly 3 selections means respondents who might have chosen 1 or 5 factors were constrained. This inflates mid-tier factors and suppresses both dominant and marginal ones.
4. **Single model.** All responses were generated by gpt-4o. A different model might weight factors differently.
5. **No interaction effects.** The study treats factors independently. In reality, shoppers may trade off appearance vs. price, or packaging vs. ingredients, in ways this design does not capture. A conjoint study would better reveal these trade-offs.

---

## Files Generated

| File | Description |
|------|-------------|
| [survey.py](survey.py) | Survey definition (QuestionCheckBox) |
| [agents.py](agents.py) | 25 diverse shopper agent definitions |
| [run.py](run.py) | Execution script |
| [results.csv](results.csv) | Raw results from Expected Parrot |
| [analyze.py](analyze.py) | Analysis and tabulation script |
| [make_charts.py](make_charts.py) | Chart generation script |
| [overall_factors.png](overall_factors.png) | Bar chart of overall factor frequency |
| [factors_by_income.png](factors_by_income.png) | Grouped bar chart by income level |
| [factors_by_age.png](factors_by_age.png) | Grouped bar chart by age group |
| [report.md](report.md) | This report |
| [report.html](report.html) | HTML version of this report |

---

---

## Reproducibility

This study was built with [EDSL](https://github.com/expectedparrot/edsl), a Python library for AI-powered survey research.

To reproduce:

```bash
pip install edsl
python run.py
python analyze.py
python make_charts.py
```

Results: [View on Expected Parrot](https://www.expectedparrot.com/content/cca87b6a-3bd7-4b61-b25e-4e00176830b5)

*Built with [EDSL](https://github.com/expectedparrot/edsl) and run on [Expected Parrot](https://www.expectedparrot.com)*
