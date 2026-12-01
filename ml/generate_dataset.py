import pandas as pd
import numpy as np

np.random.seed(42)

records = []

for _ in range(1000):

    # Monthly income
    income = np.random.randint(20000, 150001)

    # Generate expenses as realistic percentages of income
    rent = income * np.random.uniform(0.18, 0.32)
    food = income * np.random.uniform(0.08, 0.16)
    transport = income * np.random.uniform(0.04, 0.10)
    shopping = income * np.random.uniform(0.03, 0.12)
    entertainment = income * np.random.uniform(0.02, 0.08)
    other_expenses = income * np.random.uniform(0.03, 0.10)

    # Round expenses
    rent = round(rent)
    food = round(food)
    transport = round(transport)
    shopping = round(shopping)
    entertainment = round(entertainment)
    other_expenses = round(other_expenses)

    # Calculate savings
    total_expenses = (
        rent
        + food
        + transport
        + shopping
        + entertainment
        + other_expenses
    )

    savings = max(0, income - total_expenses)

    records.append([
        income,
        rent,
        food,
        transport,
        shopping,
        entertainment,
        other_expenses,
        savings
    ])

# Create DataFrame
columns = [
    "income",
    "rent",
    "food",
    "transport",
    "shopping",
    "entertainment",
    "other_expenses",
    "savings"
]

df = pd.DataFrame(records, columns=columns)

# Save dataset
df.to_csv("data/finance_data.csv", index=False)

print("Dataset created successfully!")
print("Number of records:", len(df))
print("\nFirst 5 records:")
print(df.head())

print("\nDataset saved to:")
print("data/finance_data.csv")