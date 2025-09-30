import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Create a 3D figure
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Sample coordinates (x, y, z) for a 3D line
x = [0, 1, 2]
y = [0, 1, 0]
z = [0, 0, 1]

# Plot the line
ax.plot(x, y, z)

# Add labels
ax.set_title('Simple 3D Line')
ax.set_xlabel('X axis')
ax.set_ylabel('Y axis')
ax.set_zlabel('Z axis')

# Show the plot
plt.show()
