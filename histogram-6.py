import matplotlib.pyplot as plt

# simple code to show histogram
data = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5, 5]
bins = [1, 2, 3, 4, 5, 6]  # Define the bin edges
plt.hist(data, bins=bins, edgecolor='black', alpha=0.7)

plt.title('Histogram Example')
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.yticks([0, 1, 2, 3, 4, 5])
plt.grid(axis='y', alpha=0.75)
plt.show()