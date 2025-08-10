import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Load the dataset
data = pd.read_csv("Unemployment in India.csv")  # Make sure the filename matches exactly!

# Step 2: Display first 5 rows of the data
print("First 5 rows of the dataset:")
print(data.head())

# Step 3: Show basic statistics
print("\nBasic Statistics:")
print(data.describe())

# Step 4: Plot average unemployment rate by region
plt.figure(figsize=(10, 6))
data.groupby("Region")[" Estimated Unemployment Rate (%)"].mean().plot(kind='bar', color='orange')
plt.title("Average Unemployment Rate by Region")
plt.xlabel("Region")
plt.ylabel("Unemployment Rate (%)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()