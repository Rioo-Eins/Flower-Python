import math
import turtle

screen = turtle.Screen()
screen.setup(width=800, height=800)
screen.bgcolor("black")
screen.title("Bunga Indah Gradasi")

t = turtle.Turtle()
t.speed(0)
turtle.tracer(0, 0)
t.hideturtle()


def hsv_to_rgb(h, s, v):
    i = int(h * 6)
    f = h * 6 - i
    p = v * (1 - s)
    q = v * (1 - f * s)
    r_val = v * (1 - (1 - f) * s)
    i %= 6
    if i == 0:
        r, g, b = v, r_val, p
    elif i == 1:
        r, g, b = q, v, p
    elif i == 2:
        r, g, b = p, v, r_val
    elif i == 3:
        r, g, b = p, q, v
    elif i == 4:
        r, g, b = r_val, p, v
    elif i == 5:
        r, g, b = v, p, q
    return r, g, b


total_kelopak = 360
ukuran_maksimal = 300

for i in range(total_kelopak):
    hue = i / total_kelopak
    color = hsv_to_rgb(hue, 1.0, 1.0)
    t.color(color)

    angle = i * 137.5
    rad = math.radians(angle)

    radius = (i / total_kelopak) ** 0.5 * ukuran_maksimal

    x = radius * math.cos(rad)
    y = radius * math.sin(rad)

    t.penup()
    t.goto(0, 0)
    t.pendown()
    t.width(2)
    t.goto(x, y)

    t.circle(radius * 0.08)

turtle.update()
turtle.done()
