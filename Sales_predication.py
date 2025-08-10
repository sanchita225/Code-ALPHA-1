import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error

# Step 1: Load the dataset
data = pd.read_csv("Advertising.csv")
print("First 5 rows of the dataset:")
print(data.head())

# Step 2: Select features and target
X = data[["TV"]]  # Use only TV advertising for simplicity
y = data["Sales"]

# Step 3: Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Step 4: Train the Linear Regression model
model = LinearRegression()
model.fit(X_train, y_train)

# Step 5: Make predictions
y_pred = model.predict(X_test)

# Step 6: Evaluate the model
mse = mean_squared_error(y_test, y_pred)
print("\nMean Squared Error:", mse)

# Step 7: Plot actual vs predicted sales
plt.scatter(X_test, y_test, color='blue', label='Actual Sales')
plt.plot(X_test, y_pred, color='red', label='Predicted Sales')
plt.title("TV Advertising Spend vs Sales")
plt.xlabel("TV Advertising Budget")
plt.ylabel("Sales")
plt.legend()
plt.tight_layout()
plt.show()