import turtle
import math
#Tough one, needed help again to get all of the parts of the snowman correct.
def draw_circle(t, radius, x, y, color):
    """Draws a filled circle at the given coordinates."""
    t.penup()
    t.goto(x, y - radius)
    t.fillcolor(color)
    t.begin_fill()
    t.circle(radius)
    t.end_fill()
    t.goto(x, y)
    t.pendown()


def draw_hat(t, x, y):
    t.penup()

    brim_width = 70
    brim_height = 5
    t.goto(x - brim_width / 2, y)
    t.setheading(0)
    t.fillcolor("black")
    t.begin_fill()
    for _ in range(2):
        t.forward(brim_width)
        t.right(90)
        t.forward(brim_height)
        t.right(90)
    t.end_fill()

    crown_width = 40
    crown_height = 50

    t.goto(x - crown_width / 2, y)
    t.setheading(0)
    t.fillcolor("black")
    t.begin_fill()
    for _ in range(2):
        t.forward(crown_width)
        t.left(90)
        t.forward(crown_height)
        t.left(90)
    t.end_fill()


def draw_scarf(t, x, y, color):

    t.penup()
    t.goto(x - 30, y + 5)
    t.setheading(0)
    t.fillcolor(color)
    t.begin_fill()

    t.forward(60)
    t.right(90)
    t.forward(10)
    t.right(90)
    t.forward(60)
    t.right(90)
    t.forward(10)
    t.end_fill()

    t.goto(x + 30, y - 5)
    t.setheading(-75)
    t.forward(25)
    t.left(75)
    t.forward(5)
    t.left(105)
    t.forward(25)


def draw_features(t, head_center_x, head_center_y):
    t.pensize(3)
    t.color("black")


    for offset in [-10, 10]:
        t.penup()
        t.goto(head_center_x + offset, head_center_y + 15)
        t.dot(6, "black")

    t.penup()
    t.goto(head_center_x + 3, head_center_y - 5)
    t.setheading(180)
    t.fillcolor("orange")
    t.begin_fill()
    t.pendown()
    t.forward(25)
    t.left(140)
    t.forward(18)
    t.left(80)
    t.forward(18)
    t.end_fill()

    body_center_y = head_center_y - 45
    t.penup()
    for i in range(3):
        t.goto(0, body_center_y - 20 * i)
        t.dot(8, "black")

HAT_X_MIN = -35
HAT_X_MAX = 35
HAT_Y_MIN = -70
HAT_Y_MAX = -10
click_success = False


def check_hat_click(x, y):
    global click_success
    if HAT_X_MIN <= x <= HAT_X_MAX and HAT_Y_MIN <= y <= HAT_Y_MAX:
        if not click_success:
            turtle.title("Success! You clicked the hat!")
            print("Correct! You clicked on the top hat.")
            click_success = True
    else:
        if not click_success:
            turtle.title("Miss! Try clicking on the black rectangle above the head.")
            print("Miss! That's not the top hat. Try again.")


def main():
    screen = turtle.Screen()
    screen.setup(width=600, height=800)
    screen.bgcolor("skyblue")
    screen.title("Click the Snowman's Hat!")

    t = turtle.Turtle()
    t.speed(0)
    t.hideturtle()
    t.color("black")

    bottom_y = -300
    r1 = 70
    draw_circle(t, r1, 0, bottom_y, "white")

    middle_y = bottom_y + 2 * r1 - 10
    r2 = 50
    draw_circle(t, r2, 0, middle_y, "white")

    head_y = middle_y + 2 * r2 - 10
    r3 = 30
    draw_circle(t, r3, 0, head_y, "white")

    draw_scarf(t, 0, middle_y + r2 - 5, "red")

    draw_features(t, 0, head_y)

    hat_base_y = head_y + r3 - 5
    draw_hat(t, 0, hat_base_y)

    t.penup()
    t.goto(0, 350)
    t.color("black")
    t.write("Click on the snowman's TOP HAT!", align="center", font=("Arial", 16, "bold"))

    screen.onclick(check_hat_click)

    screen.mainloop()

if __name__ == "__main__":
    main()