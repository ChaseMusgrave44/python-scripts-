# shapes.py

import turtle
from abc import ABC, abstractmethod


class Shape(ABC):


    def __init__(self, t: turtle.Turtle, color: str):

        self.t = t
        self.color = color
        self.t.color(self.color)

    @abstractmethod
    def draw(self):

        pass


class Line(Shape):

    def __init__(self, t: turtle.Turtle, color: str, x1: float, y1: float, x2: float, y2: float):

        Shape.__init__(self, t, color)
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2

    def draw(self):

        self.t.up()
        self.t.goto(self.x1, self.y1)
        self.t.down()
        self.t.goto(self.x2, self.y2)
        self.t.up()


class Circle(Shape):

    def __init__(self, t: turtle.Turtle, color: str, center_x: float, center_y: float, radius: float, fill=False,
                 fill_color=""):

        Shape.__init__(self, t, color)
        self.center_x = center_x
        self.center_y = center_y
        self.radius = radius
        self.fill = fill
        self.fill_color = fill_color

    def draw(self):

        # Calculate start point (radius straight down from center)
        start_x = self.center_x
        start_y = self.center_y - self.radius

        self.t.up()
        self.t.goto(start_x, start_y)
        self.t.down()

        if self.fill:
            self.t.fillcolor(self.fill_color or self.color)
            self.t.begin_fill()

        self.t.circle(self.radius)

        if self.fill:
            self.t.end_fill()
        self.t.up()


class Rectangle(Shape):


    def __init__(self, t: turtle.Turtle, color: str, corner_x: float, corner_y: float, width: float, height: float,
                 fill=False, fill_color=""):

        Shape.__init__(self, t, color)
        self.corner_x = corner_x
        self.corner_y = corner_y
        self.width = width
        self.height = height
        self.fill = fill
        self.fill_color = fill_color

    def draw(self):

        self.t.up()
        self.t.goto(self.corner_x, self.corner_y)
        self.t.down()

        if self.fill:
            self.t.fillcolor(self.fill_color or self.color)
            self.t.begin_fill()

        for distance in [self.width, self.height, self.width, self.height]:
            self.t.forward(distance)
            self.t.left(90)

        if self.fill:
            self.t.end_fill()
        self.t.up()

LineSegment = Line