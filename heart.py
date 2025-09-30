import tkinter as tk

# Create the main window
root = tk.Tk()
root.title("Red Heart")

# Set up canvas
canvas = tk.Canvas(root, width=300, height=300, bg="white")
canvas.pack()

# Coordinates for heart shape (scaled and centered)
heart_points = [
    150, 130,
    180, 100,
    210, 100,
    230, 120,
    230, 150,
    150, 230,
    70, 150,
    70, 120,
    90, 100,
    120, 100
]

# Draw the heart
canvas.create_polygon(heart_points, fill='red', outline='black', width=2, smooth=True)

# Run the app
root.mainloop()
