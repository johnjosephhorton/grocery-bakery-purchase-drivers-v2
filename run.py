"""Run the bakery pastry preferences study and save results."""

from survey import survey
from agents import agents

results = survey.by(agents).run()

# Print summary table
results.select(
    "agent.persona", "answer.top3_bakery_factors"
).print(format="rich")

# Save results locally
results.to_csv("results.csv")
print("\nResults saved to results.csv")
