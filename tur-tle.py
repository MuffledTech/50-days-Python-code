import turtle  # import the turtle module

# Create a screen (the window where turtle draws)
screen = turtle.Screen()
screen.bgcolor("black")  # set background color

# Create a turtle object
pen = turtle.Turtle()
pen.shape("turtle")      # change turtle shape
pen.color("white")       # set turtle color
pen.pensize(15)           # thickness of the pen

# Move the turtle forward
pen.forward(100)

# Turn the turtle
pen.left(90)
pen.forward(100)
pen.right(90)

# Draw a square using a loop
for _ in range(4):
    pen.forward(100)
    pen.left(90)

pen.forward(100)  # Move forward again
# Draw a circle
pen.circle(50)  # Draw a circle with radius 50
# Keep the window open until clicked
screen.exitonclick()
