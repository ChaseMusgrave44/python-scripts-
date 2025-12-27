# testshapes.py

import turtle
from shapes import Line, Circle, Rectangle, LineSegment


def setup_turtle(speed=0):

    screen = turtle.Screen()
    screen.setup(width=800, height=600)
    screen.title("OOP Shapes: House and Stick Figure")

    artist = turtle.Turtle()
    artist.hideturtle()
    artist.speed(speed)
    artist.pensize(2)
    return artist


def draw_house(t: turtle.Turtle):

    house_body = Rectangle(t, "darkgreen", -200, -100, 180, 150, fill=True, fill_color="lightgreen")
    house_body.draw()


    door = Rectangle(t, "brown", -160, -100, 40, 70, fill=True, fill_color="saddlebrown")
    door.draw()

    window = Circle(t, "navy", -50, 0, 30, fill=True, fill_color="lightblue")
    window.draw()

    t.up()
    t.color("sienna")


    Line(t, "sienna", -200, 50, -110, 150).draw()

    Line(t, "sienna", -110, 150, -20, 50).draw()

    Line(t, "sienna", -20, 50, -200, 50).draw()

    t.up()
    t.goto(-110, 150)
    t.write("HOME", align="center", font=("Arial", 12, "bold"))


def draw_stick_figure(t: turtle.Turtle):

    t.up()
    t.goto(100, -100)
    t.down()
    t.color("black")

    head = Circle(t, "black", 100, 100, 30, fill=True, fill_color="peachpuff")
    head.draw()

    body = LineSegment(t, "blue", 100, 70, 100, -20).draw()

    LineSegment(t, "red", 100, 40, 50, 10).draw()
    LineSegment(t, "red", 100, 40, 150, 10).draw()

    LineSegment(t, "black", 100, -20, 70, -80).draw()
    LineSegment(t, "black", 100, -20, 130, -80).draw()

    t.up()
    t.goto(100, 150)
    t.write("Stick Guy", align="center", font=("Arial", 12, "normal"))


def main():
    artist = setup_turtle(speed=5)

    draw_house(artist)
    draw_stick_figure(artist)

    turtle.done()


if __name__ == "__main__":
    main()