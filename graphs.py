import matplotlib.pyplot as plt
import pandas as pd

# Sample data
data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "Sales": [120, 150, 170, 130, 180, 200],
    "Expenses": [100, 130, 140, 120, 160, 170]
}

# Convert to DataFrame
df = pd.DataFrame(data)

# Line graph
plt.figure(figsize=(8,5))
plt.plot(df["Month"], df["Sales"], marker='o', label="Sales")
plt.plot(df["Month"], df["Expenses"], marker='s', label="Expenses")
plt.title("Sales vs Expenses (Line Graph)")
plt.xlabel("Month")
plt.ylabel("Amount")
plt.legend()
plt.grid(True)
plt.show()

# Bar graph
plt.figure(figsize=(8,5))
plt.bar(df["Month"], df["Sales"], color="blue", alpha=0.6, label="Sales")
plt.bar(df["Month"], df["Expenses"], color="red", alpha=0.6, label="Expenses")
plt.title("Sales vs Expenses (Bar Graph)")
plt.xlabel("Month")
plt.ylabel("Amount")
plt.legend()
plt.show()

# Scatter plot
plt.figure(figsize=(8,5))
plt.scatter(df["Sales"], df["Expenses"], color="green", marker="x")
plt.title("Sales vs Expenses (Scatter Plot)")
plt.xlabel("Sales")
plt.ylabel("Expenses")
plt.grid(True)
plt.show()

# Pie chart
plt.figure(figsize=(6,6))
plt.pie(df["Sales"], labels=df["Month"], autopct="%1.1f%%", startangle=90)
plt.title("Sales Distribution (Pie Chart)")
plt.show()
