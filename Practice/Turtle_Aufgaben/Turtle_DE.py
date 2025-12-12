
import turtle

# Bildschirm einstellen
screen = turtle.Screen()
screen.bgcolor("white")
screen.title("Deutschlandflagge")

t = turtle.Turtle()
t.speed(5)

# Funktion zum Zeichnen eines farbigen Streifens
def zeichne_streifen(farbe, breite, hoehe):
    t.fillcolor(farbe)
    t.begin_fill()
    for _ in range(2):
        t.forward(breite)
        t.right(90)
        t.forward(hoehe)
        t.right(90)
    t.end_fill()

# Startposition
t.penup()
t.goto(-150, 100)
t.pendown()

# Streifen zeichnen
breite = 300
hoehe = 50

farben = ["black", "red", "gold"]
for farbe in farben:
    zeichne_streifen(farbe, breite, hoehe)
    t.right(90)
    t.forward(hoehe)
    t.left(90)

t.hideturtle()
screen.exitonclick()
