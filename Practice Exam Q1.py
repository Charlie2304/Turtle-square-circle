import turtle
import random

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("black")

# Create the turtle
pen = turtle.Turtle()
pen.speed(0)
pen.pensize(2)

# Function to draw a square using a for loop
def draw_square(size):
    pen.color(random.choice(["red", "blue", "green", "yellow", "purple", "orange"]))
    for i in range(4):
        pen.forward(size)
        pen.right(90)

# Function to move the turtle and rotate
def move_turtle(angle):
    pen.up()
    pen.forward(20)
    pen.right(angle)
    pen.down()

# Main program loop using a while loop
shape_count = 0
while shape_count < 36:
    draw_square(100)
    move_turtle(10)
    shape_count += 1

# Exit on click
screen.exitonclick()
