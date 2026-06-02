import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from catboost import CatBoostClassifier

# Load dataset
# Replace with your dataset file name if different

data = pd.read_csv("PCOS_data.csv")

# Convert object columns to numeric

data["AMH(ng/mL)"] = pd.to_numeric(data["AMH(ng/mL)"], errors="coerce")
data["II    beta-HCG(mIU/mL)"] = pd.to_numeric(
    data["II    beta-HCG(mIU/mL)"], errors="coerce"
)

# Fill missing numeric values
numeric_cols = data.select_dtypes(include=['number']).columns
data[numeric_cols] = data[numeric_cols].fillna(data[numeric_cols].mean())

# Selected important features
features = [
    " Age (yrs)",
    "Weight (Kg)",
    "BMI",
    "Cycle length(days)",
    "FSH/LH",
    "AMH(ng/mL)",
    "Weight gain(Y/N)",
    "hair growth(Y/N)",
    "Pimples(Y/N)"
]

# Input and Output
X = data[features]
y = data["PCOS (Y/N)"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.30,
    random_state=42
)

# CatBoost Model
model = CatBoostClassifier(
    iterations=200,
    learning_rate=0.05,
    depth=5,
    verbose=0
)

# Train model
model.fit(X_train, y_train)

# Save model and features
joblib.dump((model, features), "pcos_catboost_model.pkl")

print("Model trained and saved successfully")