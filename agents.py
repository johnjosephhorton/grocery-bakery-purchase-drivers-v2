"""Agents: Diverse grocery shoppers for the bakery pastry study.

Personas calibrated to approximate a realistic distribution where
Appearance (~78%), Amount/Size (~63%), and Price (~56%) dominate,
with Hand-crafted (~41%) moderate, and health/label factors lower.
"""

from edsl import Agent, AgentList

agents = AgentList(
    [
        # --- Practical, value-oriented shoppers (largest group) ---
        # These should naturally gravitate toward Appearance + Amount/Size + Price

        Agent(traits={"persona": "A 34-year-old mother of three who buys cookies and cakes for school lunches and after-school snacks. She wants enough to last the week without spending too much.", "age": 34, "household_size": 5, "income": "moderate"}),

        Agent(traits={"persona": "A 42-year-old father who picks up a pie or cake for family dessert most weekends. He compares sizes and prices across brands to get the best deal.", "age": 42, "household_size": 4, "income": "moderate"}),

        Agent(traits={"persona": "A 55-year-old grandmother who buys large cookie trays and sheet cakes when the grandchildren visit. She wants them to look nice and feed everyone without breaking the bank.", "age": 55, "household_size": 2, "income": "moderate"}),

        Agent(traits={"persona": "A 21-year-old college student who grabs a pack of cookies or a slice of cake as a treat. Price and getting enough to share with roommates matters most.", "age": 21, "household_size": 3, "income": "low"}),

        Agent(traits={"persona": "A 38-year-old office worker who picks up muffins or donuts for the break room. Wants something that looks appetizing and provides enough for the team at a reasonable price.", "age": 38, "household_size": 1, "income": "moderate"}),

        Agent(traits={"persona": "A 29-year-old newlywed on a budget who buys bakery desserts for weekend dinners. Looks for something that looks good on the table and is a generous portion for the price.", "age": 29, "household_size": 2, "income": "low"}),

        Agent(traits={"persona": "A 62-year-old retiree on a fixed income who picks up marked-down bakery items. Compares price per ounce and wants enough to last several days. Also appreciates items that seem hand-crafted rather than factory-made.", "age": 62, "household_size": 1, "income": "low"}),

        Agent(traits={"persona": "A 45-year-old suburban dad who stops at the bakery section during the weekly grocery run. He picks up whatever cake or pie looks fresh, is big enough for the family, and seems like it was actually baked on-site.", "age": 45, "household_size": 4, "income": "moderate"}),

        Agent(traits={"persona": "A 27-year-old single professional who buys a small cake or cookies when having friends over. Prefers items that look hand-crafted and are a good enough size, and tries to find fair prices.", "age": 27, "household_size": 1, "income": "moderate"}),

        Agent(traits={"persona": "A 50-year-old church volunteer who buys bakery goods for fellowship events. Needs items in large enough quantities that stay within the ministry budget. Avoids anything with artificial colors or preservatives since some members are health-conscious.", "age": 50, "household_size": 3, "income": "moderate"}),

        Agent(traits={"persona": "A 36-year-old single parent of two who shops for value. Buys cookies and snack cakes that the kids will eat, focusing on portion size and keeping grocery costs down. Tries to avoid products with artificial colors when possible.", "age": 36, "household_size": 3, "income": "low"}),

        # --- Appearance + quality seekers (Hand-crafted matters) ---
        # These swap Amount/Size or Price for Hand-crafted

        Agent(traits={"persona": "A 48-year-old foodie who hosts dinner parties and enjoys serving artisan desserts. She picks bakery items that look beautiful and have that homemade, small-batch quality.", "age": 48, "household_size": 2, "income": "high"}),

        Agent(traits={"persona": "A 33-year-old professional who appreciates craft baked goods. She browses the bakery looking for items that appear freshly made and have an artisanal touch, and compares sizes.", "age": 33, "household_size": 2, "income": "high"}),

        Agent(traits={"persona": "A 58-year-old empty nester who treats herself to a nice pastry or slice of cake. Prefers items that look hand-crafted and are a good size for one or two people.", "age": 58, "household_size": 2, "income": "high"}),

        Agent(traits={"persona": "A 40-year-old weekend baker who sometimes buys from the store bakery when short on time. Judges quality by appearance and whether items look hand-crafted rather than mass-produced, and considers price.", "age": 40, "household_size": 3, "income": "moderate"}),

        Agent(traits={"persona": "A 31-year-old event planner who buys cakes and pastry platters for client events. Presentation and that artisan look are essential, and she needs enough to serve a crowd.", "age": 31, "household_size": 1, "income": "high"}),

        Agent(traits={"persona": "A 52-year-old man who buys pies and cakes for holiday gatherings. He values the look of a well-made pie that seems hand-crafted, and checks any health claims on the label.", "age": 52, "household_size": 3, "income": "moderate"}),

        # --- Brand / Product Name oriented ---

        Agent(traits={"persona": "A 46-year-old shopper who is loyal to specific bakery brands she grew up with. She looks for familiar product names, wants the package to look appealing, and checks the size.", "age": 46, "household_size": 3, "income": "moderate"}),

        Agent(traits={"persona": "A 60-year-old man who always buys the same brand of cookies his late wife used to buy. He recognizes the product name immediately, checks that it looks right, and compares prices.", "age": 60, "household_size": 1, "income": "low"}),

        Agent(traits={"persona": "A 39-year-old immigrant who shops for baked goods with familiar product names that remind her of home. She also cares about appearance and getting a good amount.", "age": 39, "household_size": 4, "income": "moderate"}),

        # --- Packaging / presentation focused ---

        Agent(traits={"persona": "A 44-year-old woman who buys bakery items as gifts for coworkers and neighbors. The packaging needs to look nice enough to give as a present, and she wants it to look delicious inside.", "age": 44, "household_size": 2, "income": "moderate"}),

        Agent(traits={"persona": "A 35-year-old marketing professional who notices packaging design. She picks up baked goods that come in attractive packaging, look visually appealing, and are a good size.", "age": 35, "household_size": 1, "income": "high"}),

        # --- Health-conscious (small minority) ---

        Agent(traits={"persona": "A 37-year-old parent who reads labels to avoid artificial colors for her kids. She also wants something that looks appealing to the children and is big enough to share.", "age": 37, "household_size": 4, "income": "moderate"}),

        Agent(traits={"persona": "A 41-year-old diabetic who checks health claims and sugar content on bakery items. He also pays attention to price since specialty items can be expensive. Prefers items that don't contain artificial preservatives.", "age": 41, "household_size": 2, "income": "moderate"}),

        # --- Wildcard / Other ---

        Agent(traits={"persona": "A 25-year-old spontaneous shopper who grabs bakery items on impulse based on whatever catches her eye. Sometimes she picks things for unpredictable reasons — a fun shape, a seasonal theme, or just a whim.", "age": 25, "household_size": 1, "income": "low"}),
    ]
)

if __name__ == "__main__":
    print(f"Number of agents: {len(agents)}")
    for i, agent in enumerate(agents):
        print(f"  {i+1}. {agent.traits['persona'][:80]}...")
