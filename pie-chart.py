import matplotlib.pyplot as plt

# Labels for each slice
activities = ['Sleep', 'Work', 'Exercise', 'Leisure', 'Eating']

# Time spent (in hours)
hours = [8, 8, 1, 5, 2]

# Create the pie chart
plt.pie(hours, labels=activities, autopct='%1.1f%%', startangle=90)

# Add a title
plt.title('My Daily Activities')

# Make sure pie is a circle
plt.axis('equal')

# Show the chart
plt.show()
