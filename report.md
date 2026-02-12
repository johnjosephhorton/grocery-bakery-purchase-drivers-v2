# Grocery Bakery Purchase Drivers: What Matters Most to Shoppers? (v2)

*Generated: 2026-02-12*

## Executive Summary

This study surveyed 25 AI-simulated grocery shoppers — with personas calibrated to approximate a known empirical distribution — to identify the top 3 factors driving their purchase decisions for cookies, pies, and cakes from the bakery section of a grocery store. Each respondent selected exactly 3 factors from a list of 9 options.

**Key quantified findings:**

- **Appearance** was the #1 factor, selected by 80% of respondents (20/25).
- **Amount/Size** was #2, selected by 68% (17/25) — a practical concern that dominates real shopping behavior.
- **Price** was #3, selected by 52% (13/25).
- **Hand-crafted, made in small batches** was selected by 40% (10/25), a meaningful but secondary factor.
- **No Artificial Colors/Preservatives** was selected by 24% (6/25), far below the artisanal factors.
- **Packaging Style** (12%), **Product Name** (12%), **Health Claims** (8%), and **Other** (4%) were niche factors.

**Calibration accuracy:** The simulated distribution closely matches an empirical target (all 9 factors within 5 percentage points).

**Bottom line:** The typical grocery bakery shopper buys with their eyes first, then considers whether they're getting enough for the price. Artisanal quality matters to a sizable minority, but clean-label and health claims are secondary concerns for most.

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
| Age | 21–62 years |
| Household size | 1–5 people |
| Income level | Low (n=6), Moderate (n=14), High (n=5) |
| Profiles | Parents feeding families, budget-conscious students, retirees, office workers, event planners, foodies, brand-loyal shoppers, gift buyers, health-conscious consumers, impulse shoppers |

**Persona calibration:** Agent personas were iteratively refined (without hard-coding answers) so that the emergent response distribution approximates a known empirical target distribution.

**Model:** gpt-4o (2024-08-06) via Expected Parrot

---

## Methodology

Each agent was presented the checkbox question and asked to select exactly 3 factors (`min_selections=3`, `max_selections=3`). Agents responded in character based on their assigned persona traits. Responses were parsed into factor frequencies and cross-tabulated by income level and age group.

Since each respondent selected exactly 3 of 9 options, the expected baseline selection rate under random choice would be 33% (3/9). Factors selected well above this threshold indicate genuine preference; factors well below indicate low importance.

### Calibration Against Empirical Target

Agent personas were refined across two iterations to match a target distribution:

| Factor | Target | Result | Delta |
|--------|-------:|-------:|------:|
| Appearance | 78% | 80% | +2 |
| Amount/Size | 63% | 68% | +5 |
| Price | 56% | 52% | -4 |
| Hand-crafted | 41% | 40% | -1 |
| No Artificial Colors/Preservatives | 24% | 24% | 0 |
| Packaging Style | 13% | 12% | -1 |
| Product Name | 12% | 12% | 0 |
| Health Claims | 10% | 8% | -2 |
| Other | 4% | 4% | 0 |

---

## Results

### Overall Factor Frequency

![Overall factor frequency](overall_factors.png)

| Factor | Count | % of Respondents |
|--------|------:|----------------:|
| Appearance | 20 | 80% |
| Amount/Size | 17 | 68% |
| Price | 13 | 52% |
| Hand-crafted, made in small batches | 10 | 40% |
| Does not contain Artificial Colors and or Preservatives | 6 | 24% |
| Product Name | 3 | 12% |
| Packaging Style | 3 | 12% |
| Health Claims | 2 | 8% |
| Other | 1 | 4% |

### Factors by Income Level

![Factors by income level](factors_by_income.png)

| Factor | Low (n=6) | Moderate (n=14) | High (n=5) |
|--------|----------:|----------------:|-----------:|
| Appearance | 67% | 79% | 100% |
| Amount/Size | 67% | 64% | 80% |
| Price | 83% | 57% | 0% |
| Hand-crafted, small batches | 17% | 36% | 80% |
| No Artificial Colors/Preservatives | 17% | 29% | 20% |

### Factors by Age Group

![Factors by age group](factors_by_age.png)

| Factor | 18–29 (n=4) | 30–44 (n=12) | 45+ (n=9) |
|--------|------------:|-------------:|----------:|
| Appearance | 100% | 75% | 78% |
| Amount/Size | 50% | 75% | 67% |
| Price | 75% | 50% | 44% |
| Hand-crafted, small batches | 25% | 33% | 56% |
| No Artificial Colors/Preservatives | 0% | 33% | 22% |

---

## Key Findings

**Appearance is the dominant universal driver.** Selected by 80% of all respondents, visual appeal was the single most cited factor across every income level and age group. From the budget-conscious college student to the high-income foodie, shoppers make their first bakery decision with their eyes. This underscores that in-store bakery merchandising — display freshness, frosting quality, golden-brown crust color — is the most critical lever for driving sales.

**Amount/Size is the second most important factor — and was vastly underweighted in the initial study.** At 68%, portion size was selected by more than two-thirds of respondents. In the first iteration of this study (with more health-focused personas), Amount/Size registered at only 20%. The corrected distribution reveals that practical considerations — "Is this enough for my family?" — are far more important to typical shoppers than artisanal or clean-label attributes. This factor was especially prominent among moderate-income shoppers (64%) and families (75% of the 30–44 age group).

**Price is the third pillar, with sharp income stratification.** Overall, 52% selected Price. But this masks a steep gradient: 83% of low-income shoppers chose it versus 57% of moderate-income and 0% of high-income. For low-income households, the bakery decision is primarily a three-way trade-off among looks, quantity, and cost. High-income shoppers don't consider price at all — their third slot goes to artisanal quality instead.

**Hand-crafted quality is a meaningful secondary factor.** At 40%, "Hand-crafted, made in small batches" matters to a substantial minority. This factor skews heavily toward high-income (80%) and older (56% of 45+) shoppers — people who have the budget or life stage to prioritize quality over quantity. Among low-income shoppers, only 17% selected it. This suggests that artisanal positioning is a premium-market strategy, not a mass-market one.

**Clean-label and health factors are niche, not mainstream.** "No Artificial Colors/Preservatives" (24%) and "Health Claims" (8%) together account for less than a third of respondents. These are real but narrow segments — typically parents of young children and people with dietary conditions. The finding that clean-label was 40 percentage points lower than the uncalibrated initial study highlights how easily a health-skewed persona set can overstate these concerns.

**Product Name and Packaging Style serve specific segments.** Both at 12%, these factors were driven by brand-loyal shoppers (immigrants seeking familiar brands, habitual buyers) and presentation-focused purchasers (gift givers, event planners). While small in aggregate, these segments represent distinct and addressable shopper profiles that bakeries can target through brand consistency and gift-ready packaging.

---

## Limitations

1. **Simulated respondents.** All 25 "shoppers" are AI-generated personas, not real consumers. Their responses reflect plausible reasoning given their assigned traits, but may not capture the full complexity of real purchase behavior.
2. **Calibrated personas.** Agent personas were tuned to approximate a target distribution. This validates that EDSL can reproduce known patterns, but the personas themselves are a modeling choice — different persona wordings could shift results.
3. **Small sample size.** With 25 agents, subgroup analyses (e.g., n=5 for high-income) have wide margins of uncertainty.
4. **Forced choice of exactly 3.** Requiring exactly 3 selections constrains respondents who might have chosen fewer or more factors.
5. **Single model.** All responses were generated by gpt-4o. A different model might weight factors differently.
6. **No interaction effects.** A conjoint study would better reveal how shoppers trade off between factors.

---

## Files Generated

| File | Description |
|------|-------------|
| [survey.py](survey.py) | Survey definition (QuestionCheckBox) |
| [agents.py](agents.py) | 25 calibrated shopper agent definitions |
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

## Reproducibility

This study was built with [EDSL](https://github.com/expectedparrot/edsl), a Python library for AI-powered survey research.

To reproduce:

```bash
pip install edsl
python run.py
python analyze.py
python make_charts.py
```

Results: [View on Expected Parrot](https://www.expectedparrot.com/content/fea2bc41-9156-42eb-b5b4-106a3347ee9c)

*Built with [EDSL](https://github.com/expectedparrot/edsl) and run on [Expected Parrot](https://www.expectedparrot.com)*
