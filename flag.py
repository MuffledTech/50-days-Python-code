import tkinter as tk

# Window setup
root = tk.Tk()
root.title("Flag of Nepal")
canvas = tk.Canvas(root, width=400, height=400, bg="white")
canvas.pack()

# Scale factor to adjust size
scale = 1.2

# Points for the outer (blue bordered) flag shape (traditional flag shape)
# Coordinates scaled for better fit
border_points = [
    50, 50,
    200, 200,
    110, 200,
    250, 350,
    50, 350
]

# Scale points
border_points = [int(x * scale) for x in border_points]

# Draw the outer blue border
canvas.create_polygon(border_points, outline='blue', fill='blue', width=6)

# Inner red area shape, slightly inset from the border
red_points = [
    60, 60,
    190, 190,
    120, 190,
    240, 340,
    60, 340
]
red_points = [int(x * scale) for x in red_points]

# Draw red inner flag shape
canvas.create_polygon(red_points, outline='crimson', fill='crimson', width=1)

# Draw moon (upper triangle): crescent effect with two overlapping circles
x1, y1, r1 = 100 * scale, 120 * scale, 20 * scale
canvas.create_oval(x1 - r1, y1 - r1, x1 + r1, y1 + r1, fill='white', outline='white')
# Cover part to make crescent
canvas.create_oval(x1 - r1 + 5, y1 - r1, x1 + r1 + 5, y1 + r1, fill='crimson', outline='crimson')

# Draw sun (lower triangle)
x2, y2, r2 = 160 * scale, 270 * scale, 20 * scale
canvas.create_oval(x2 - r2, y2 - r2, x2 + r2, y2 + r2, fill='white', outline='white')

# Display
root.mainloop()
