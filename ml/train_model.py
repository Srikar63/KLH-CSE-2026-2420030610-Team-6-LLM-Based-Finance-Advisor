import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
from xgboost import XGBRegressor
import joblib

# Load dataset
data = pd.read_csv("data/finance_data.csv")

# Features
X = data[
    [
        "income",
        "rent",
        "food",
        "transport",
        "shopping",
        "entertainment",
        "other_expenses"
    ]
]

# Target
y = data["savings"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Create XGBoost model
model = XGBRegressor(
    n_estimators=200,
    max_depth=4,
    learning_rate=0.05,
    random_state=42
)

# Train model
model.fit(X_train, y_train)

# Predict
predictions = model.predict(X_test)

# Evaluation
mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print("Model Training Completed!")
print("--------------------------")
print(f"Mean Absolute Error: ₹{mae:.2f}")
print(f"R² Score: {r2:.2f}")

# Save model
joblib.dump(model, "ml/savings_model.pkl")

print("\nModel saved successfully!")
print("Location: ml/savings_model.pkl")
