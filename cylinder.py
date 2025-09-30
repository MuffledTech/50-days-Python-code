import math
import matplotlib.pyplot as plt
import numpy as np

# Function to calculate and display properties
def cylinder_properties(radius, height):
    base_area = math.pi * radius**2
    csa = 2 * math.pi * radius * height
    tsa = 2 * base_area + csa
    volume = base_area * height

    print(f"\n📏 Properties of Cylinder (r = {radius}, h = {height}):")
    print(f"Base Area         = {base_area:.2f} units²")
    print(f"Curved Surface Area (CSA) = {csa:.2f} units²")
    print(f"Total Surface Area (TSA)  = {tsa:.2f} units²")
    print(f"Volume            = {volume:.2f} units³")

    return base_area, csa, tsa, volume

# Function to draw 3D cylinder
def draw_cylinder(radius, height):
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')

    # Create data for the cylinder surface
    z = np.linspace(0, height, 100)
    theta = np.linspace(0, 2 * np.pi, 100)
    theta_grid, z_grid = np.meshgrid(theta, z)
    x_grid = radius * np.cos(theta_grid)
    y_grid = radius * np.sin(theta_grid)

    # Draw the cylinder surface
    ax.plot_surface(x_grid, y_grid, z_grid, color='skyblue', alpha=0.7, edgecolor='gray')

    # Draw the top and bottom circles
    circle_x = radius * np.cos(theta)
    circle_y = radius * np.sin(theta)
    ax.plot(circle_x, circle_y, 0, color='black')           # bottom
    ax.plot(circle_x, circle_y, height, color='black')      # top

    ax.set_title("3D Cylinder")
    ax.set_xlabel("X axis")
    ax.set_ylabel("Y axis")
    ax.set_zlabel("Height")
    ax.set_box_aspect([1, 1, height / radius])  # Aspect ratio

    plt.show()

# Main program
def main():
    print("🔵 CYLINDER CALCULATOR 🔵")
    try:
        radius = float(input("Enter radius of the cylinder: "))
        height = float(input("Enter height of the cylinder: "))

        if radius <= 0 or height <= 0:
            print("❌ Radius and height must be positive numbers.")
            return

        draw_cylinder(radius, height)
        cylinder_properties(radius, height)

    except ValueError:
        print("❌ Invalid input. Please enter numerical values.")

# Run the program
if __name__ == "__main__":
    main()
