import colorgram
from random import *
import turtle as t
t.colormode(255)

# rgb_colors = []
# colors = colorgram.extract('hirst.jpg', 20)
# print(colors)
# for color in colors:
#     r = color.rgb[0]
#     g = color.rgb[1]
#     b = color.rgb[2]
#     rgb_colors.append((r,g,b))
# print(rgb_colors)
color_list = [(236, 35, 109), (146, 26, 66), (10, 145, 91), (238, 73, 35), (223, 166, 47), (178, 159, 47), (28, 124, 190), (46, 190, 231), (82, 24, 84), (245, 220, 45), (184, 38, 103), (126, 192, 82), (252, 224, 0), (201, 63, 32), (56, 174, 103), (151, 27, 24)]
paint = t.Turtle()
paint.hideturtle()

paint.penup()
paint.setheading(225)
paint.forward(300)
x = paint.xcor()
paint.setheading(0)

for _ in range(9):
    paint.teleport(x,paint.ycor() + 50)
    paint.dot(20, choice(color_list))
    for _ in range(9):
        paint.teleport(paint.xcor() + 50)
        paint.dot(20, choice(color_list))
screen = t.Screen()
screen.exitonclick()
