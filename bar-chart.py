import matplotlib.pyplot as plt

# Sample data for the bar chart
fruits = ['Apples', 'Bananas', 'Cherries', 'Dates', 'Elderberries']
quantities = [10, 24, 36, 18, 5]

# Create a bar chart
plt.bar(fruits, quantities, color='skyblue')

# Add title and axis labels
plt.title('Fruit Quantity Bar Chart')
plt.xlabel('Fruits')
plt.ylabel('Quantity')

# Add grid for better readability
plt.grid(axis='y')

# Show the plot
plt.show()
