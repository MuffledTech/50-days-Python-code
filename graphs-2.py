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

def line_chart():
    plt.figure(figsize=(8,5))
    plt.plot(df["Month"], df["Sales"], marker='o', label="Sales")
    plt.plot(df["Month"], df["Expenses"], marker='s', label="Expenses")
    plt.title("Sales vs Expenses (Line Graph)")
    plt.xlabel("Month")
    plt.ylabel("Amount")
    plt.legend()
    plt.grid(True)
    plt.show()

def bar_chart():
    plt.figure(figsize=(8,5))
    plt.bar(df["Month"], df["Sales"], color="blue", alpha=0.6, label="Sales")
    plt.bar(df["Month"], df["Expenses"], color="red", alpha=0.6, label="Expenses")
    plt.title("Sales vs Expenses (Bar Graph)")
    plt.xlabel("Month")
    plt.ylabel("Amount")
    plt.legend()
    plt.show()

def scatter_plot():
    plt.figure(figsize=(8,5))
    plt.scatter(df["Sales"], df["Expenses"], color="green", marker="x")
    plt.title("Sales vs Expenses (Scatter Plot)")
    plt.xlabel("Sales")
    plt.ylabel("Expenses")
    plt.grid(True)
    plt.show()

def pie_chart():
    plt.figure(figsize=(6,6))
    plt.pie(df["Sales"], labels=df["Month"], autopct="%1.1f%%", startangle=90)
    plt.title("Sales Distribution (Pie Chart)")
    plt.show()

# Menu loop
while True:
    print("\nChoose a graph to visualize:")
    print("1. Line Chart")
    print("2. Bar Chart")
    print("3. Scatter Plot")
    print("4. Pie Chart")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        line_chart()
    elif choice == "2":
        bar_chart()
    elif choice == "3":
        scatter_plot()
    elif choice == "4":
        pie_chart()
    elif choice == "5":
        print("Exiting... Goodbye!")
        break
    else:
        print("Invalid choice. Please enter a number between 1-5.")
