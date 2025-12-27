import math
import turtle


tut = turtle.Turtle()

def drawcircle(center_x, center_y, radius):

    distance = (2.0 * math.pi * radius) / 120.0

    tut.up()
    tut.goto(center_x, center_y - radius)
    tut.down()

    tut.setheading(90)

    for _ in range(120):
        tut.forward(distance)
        tut.left(3)

drawcircle(0, 0, 100)

turtle.done()
