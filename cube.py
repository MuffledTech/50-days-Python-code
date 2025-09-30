import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

# Define the 8 vertices of a cube
vertices = [
    [0, 0, 0],  # Point 0
    [1, 0, 0],  # Point 1
    [1, 1, 0],  # Point 2
    [0, 1, 0],  # Point 3
    [0, 0, 1],  # Point 4
    [1, 0, 1],  # Point 5
    [1, 1, 1],  # Point 6
    [0, 1, 1]   # Point 7
]

# Define the 6 faces of the cube using the vertex indices
faces = [
    [vertices[0], vertices[1], vertices[2], vertices[3]],  # Bottom
    [vertices[4], vertices[5], vertices[6], vertices[7]],  # Top
    [vertices[0], vertices[1], vertices[5], vertices[4]],  # Front
    [vertices[2], vertices[3], vertices[7], vertices[6]],  # Back
    [vertices[1], vertices[2], vertices[6], vertices[5]],  # Right
    [vertices[0], vertices[3], vertices[7], vertices[4]]   # Left
]

# Create 3D plot
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Create a 3D polygon collection
cube = Poly3DCollection(faces, facecolors='lightblue', edgecolors='black', linewidths=1, alpha=0.8)
ax.add_collection3d(cube)

# Set limits for axes
ax.set_xlim(0, 1.5)
ax.set_ylim(0, 1.5)
ax.set_zlim(0, 1.5)

# Set labels
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
ax.set_title('Simple 3D Cube')

# Show the plot
plt.show()
