from src.database import load_data, search_facts

load_data()

results = search_facts(
    "Football",
    "world cup history"
)

print(results)