import matplotlib.pyplot as plt

# Sample data
columns = ('Name', 'Age', 'Country')
rows = ['1', '2', '3']
data = [
    ['Ram', 20, 'Nepal'],
    ['Sita', 22, 'India'],
    ['John', 25, 'USA']
]

# Create a figure and axis
fig, ax = plt.subplots()

# Hide axes
ax.axis('off')

# Create the table
table = plt.table(cellText=data,
                  colLabels=columns,
                  rowLabels=rows,
                  loc='center')

# Resize the table
table.scale(1, 2)

plt.title('Simple Table Example')
plt.show()
# This code creates a simple table using matplotlib and displays it in a plot.