# House Price Prediction using Linear Regression


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# -----------------------------
# 1. Load Dataset
# -----------------------------
data = pd.read_excel("data.xlsx")

# Select relevant features
features = ['sqft_living', 'bedrooms', 'bathrooms']
target = 'price'

X = data[features]
y = data[target]

# -----------------------------
# 2. Handle Missing Values
# -----------------------------
X = X.fillna(X.mean())
y = y.fillna(y.mean())

# -----------------------------
# 3. Train-Test Split
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# -----------------------------
# 4. Train Linear Regression Model
# -----------------------------
model = LinearRegression()
model.fit(X_train, y_train)

# -----------------------------
# 5. Prediction
# -----------------------------
y_pred = model.predict(X_test)

# -----------------------------
# 6. Model Evaluation
# -----------------------------
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

print("Model Performance:")
print(f"Mean Absolute Error (MAE): {mae:.2f}")
print(f"Mean Squared Error (MSE): {mse:.2f}")
print(f"Root Mean Squared Error (RMSE): {rmse:.2f}")
print(f"R-squared Score: {r2:.4f}")

# -----------------------------
# 7. Model Coefficients
# -----------------------------
coefficients = pd.DataFrame({
    'Feature': features,
    'Coefficient': model.coef_
})

print("\nModel Coefficients:")
print(coefficients)

# -----------------------------
# 8. Visualization
# -----------------------------
plt.figure()
plt.scatter(y_test, y_pred)
plt.xlabel("Actual Price")
plt.ylabel("Predicted Price")
plt.title("Actual vs Predicted House Prices")
plt.show()

# -----------------------------
# 9. Sample Prediction
# -----------------------------
sample_house = pd.DataFrame({
    'sqft_living': [2000],
    'bedrooms': [3],
    'bathrooms': [2]
})

predicted_price = model.predict(sample_house)
print(f"\nPredicted House Price: {predicted_price[0]:.2f}")
