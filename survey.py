"""Survey: Top 3 factors for purchasing bakery pastries from a grocery store."""

from edsl import QuestionCheckBox, Survey

q_top3 = QuestionCheckBox(
    question_name="top3_bakery_factors",
    question_text=(
        "Please select your Top 3 most important reasons for purchasing "
        "cookie/pie/cake from the bakery section in a grocery store."
    ),
    question_options=[
        "Appearance",
        "Amount/Size",
        "Price",
        "Hand-crafted, made in small batches",
        "Does not contain Artificial Colors and or Preservatives",
        "Packaging Style",
        "Product Name",
        "Health Claims",
        "Other",
    ],
    min_selections=3,
    max_selections=3,
)

survey = Survey([q_top3])

if __name__ == "__main__":
    print(survey)
