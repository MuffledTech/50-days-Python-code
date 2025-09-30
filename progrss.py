import matplotlib.pyplot as plt

# Input progress for three classes
class1 = list(map(float, input("Enter progress for Class 1 (comma-separated): ").split(",")))
class2 = list(map(float, input("Enter progress for Class 2 (comma-separated): ").split(",")))
class3 = list(map(float, input("Enter progress for Class 3 (comma-separated): ").split(",")))

# Create x-axis values (e.g., months or tests)
x = list(range(1, len(class1) + 1))

# Plot the line graph
plt.plot(x, class1, marker='o', label="Class 1")
plt.plot(x, class2, marker='o', label="Class 2")
plt.plot(x, class3, marker='o', label="Class 3")

# Add labels and title
plt.xlabel("Test Number")
plt.ylabel("Progress (%)")
plt.title("Overall Progress of Classes")
plt.legend()
plt.grid(True)

# Show the graph
plt.show()
