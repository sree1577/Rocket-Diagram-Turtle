import turtle
import random

# --- Helper function to draw a filled shape from a list of points ---
def draw_shape(pen, points, color):
    pen.penup()
    pen.goto(points[0])
    pen.pendown()
    pen.color(color, color)
    pen.begin_fill()
    for point in points:
        pen.goto(point)
    pen.goto(points[0]) # Go back to the start to close the shape
    pen.end_fill()

# --- Main Drawing Code ---
# Setup the screen and turtle
screen = turtle.Screen()
screen.bgcolor("midnightblue") # A dark blue for space
pen = turtle.Turtle()
pen.speed(0) # Fastest speed

# --- Draw Stars in the background ---
pen.pensize(2)
for _ in range(30):
    x = random.randint(-400, 400)
    y = random.randint(-100, 400)
    pen.penup()
    pen.goto(x, y)
    pen.pendown()
    pen.dot(random.randint(2, 5), "white")

# --- Draw the Rocket ---
# Rocket Body (a rectangle, defined by its corner points)
body_points = [(-50, -50), (50, -50), (50, 100), (-50, 100)]
draw_shape(pen, body_points, "silver")

# Nose Cone (a triangle)
nose_cone_points = [(-50, 100), (50, 100), (0, 180)]
draw_shape(pen, nose_cone_points, "red")

# Left Fin
left_fin_points = [(-50, -30), (-90, -80), (-50, 20)]
draw_shape(pen, left_fin_points, "red")

# Right Fin
right_fin_points = [(50, -30), (90, -80), (50, 20)]
draw_shape(pen, right_fin_points, "red")

# Window (a circle)
pen.penup()
pen.goto(0, 50)
pen.pendown()
pen.color("darkgrey", "cyan")
pen.begin_fill()
pen.circle(20)
pen.end_fill()

# --- Draw the Fiery Exhaust ---
pen.penup()
pen.goto(-30, -50)
pen.pendown()
pen.pensize(5)

fire_colors = ["orange", "yellow", "red"]
for i in range(100):
    # Change color randomly
    pen.color(random.choice(fire_colors))
    
    # Random angle and distance for a jagged fire look
    angle = random.randint(240, 300)
    distance = random.randint(20, 50)
    
    # Move the turtle
    pen.setheading(angle)
    pen.forward(distance)
    
    # Reset position to the base
    pen.penup()
    pen.goto(random.uniform(-30, 30), -50)
    pen.pendown()


# --- Finishing Touches ---
pen.hideturtle()
turtle.done()