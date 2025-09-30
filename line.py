import matplotlib.pyplot as plt

# X-axis values
days = [1, 2, 3, 4, 5]

# Y-axis values for two datasets
temperature_kathmandu = [27, 29, 30, 28, 26]
temperature_pokhara = [25, 26, 28, 27, 24]

# Plot both lines
plt.plot(days, temperature_kathmandu, marker='o', label='Kathmandu', color='blue')
plt.plot(days, temperature_pokhara, marker='s', label='Pokhara', color='green')

# Add title and labels
plt.title('Temperature Over 5 Days')
plt.xlabel('Day')
plt.ylabel('Temperature (°C)')

# Add legend
plt.legend()

# Add grid
plt.grid(True)

# Show the plot
plt.show()
