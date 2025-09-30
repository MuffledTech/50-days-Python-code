# Data Analysis Program in Python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset (replace 'data.csv' with your file path)
file_path = "data.csv"
data = pd.read_csv(file_path)

# ---- 1. Basic Information ----
print("\n--- Basic Info ---")
print(data.info())

# ---- 2. First Few Rows ----
print("\n--- First 5 Rows ---")
print(data.head())

# ---- 3. Shape of Dataset ----
print("\n--- Shape (Rows, Columns) ---")
print(data.shape)

# ---- 4. Missing Values ----
print("\n--- Missing Values ---")
print(data.isnull().sum())

# ---- 5. Descriptive Statistics ----
print("\n--- Descriptive Statistics ---")
print(data.describe())

# ---- 6. Correlation Matrix ----
print("\n--- Correlation Matrix ---")
print(data.corr())

# ---- 7. Visualizations ----

# Histogram for numeric columns
data.hist(figsize=(10, 6), bins=20)
plt.suptitle("Histograms of Numeric Columns")
plt.show()

# Correlation Heatmap
plt.figure(figsize=(8, 6))
sns.heatmap(data.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

# Boxplot (for detecting outliers)
plt.figure(figsize=(10, 6))
sns.boxplot(data=data, orient="h")
plt.title("Boxplot of Numeric Features")
plt.show()
