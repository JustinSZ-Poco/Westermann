#Turtle Bibliothek
import colorsys
import turtle

screen = turtle.Screen()
screen.bgcolor("white")
screen.title("My Turtle will make a beutiful Design structure")

t = turtle.Turtle()
t.speed(10)
t.width(1)


lines = 20

for i in range(lines):
    farb = i / lines
    r, g, b = colorsys.hsv_to_rgb(farb, 1, 1)
    t.pencolor(r, g, b)

    t.forward(i * 0.2)

lines = 100
for i in range(lines):
    farb = i / lines
    r, g, b = colorsys.hsv_to_rgb(farb, 1, 1)
    t.pencolor(r, g, b)
    t.left(10)
    t.forward(i * 0.2)


screen.exitonclick()