from turtle import *
from random import *

turtle = Turtle()
colormode(255)

def random_color():
    r = randint(0, 255)
    g = randint(0, 255)
    b = randint(0, 255)
    color = (r, g, b)
    return color

def draw(num_sides):
    angle = 360 / num_sides
    for _ in range(num_sides):
        turtle.forward(100)
        turtle.right(angle)

# for sides in range(3,11):
#    draw(sides)

turtle.speed(20)
turtle.pensize(3)

def random_walk():
    rotation = [0, 90, 180, 270]
    turtle.setheading(choice(rotation))
    turtle.forward(50)

#for _ in range(100):
#    turtle.color(random_color())
#    random_walk()

def draw_circles(size):
    for i in range(int(360 / size)):
        turtle.color(random_color())
        turtle.circle(100)
        turtle.setheading(turtle.heading() + size)

draw_circles(10)

screen = Screen()
screen.exitonclick()