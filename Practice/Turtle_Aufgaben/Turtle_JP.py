
import turtle
import math
import time

# ==========================
# Parameter für die Flagge
# ==========================
flag_width = 600
flag_height = 400
strahlen = 16
kreis_radius = flag_height / 3
hintergrund_farbe = "white"

# Farbverlauf: von hellrot (innen) zu dunkelrot (außen)
start_color = (255, 100, 100)
end_color = (180, 0, 0)
gradient_steps = 30  # Anzahl der Segmente pro Strahl für den Verlauf
animation_speed = 0.1  # Sekunden Pause zwischen Strahlen (schneller!)

# ==========================
# Bildschirm einstellen
# ==========================
screen = turtle.Screen()
screen.title("Kaiserliche Japanische Kriegsflagge mit Farbverlauf und Animation")
screen.bgcolor(hintergrund_farbe)
screen.setup(width=flag_width + 50, height=flag_height + 50)
screen.colormode(255)

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

# ==========================
# Hilfsfunktionen
# ==========================
def goto(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()

def berechne_randpunkt(winkel):
    rad = math.radians(winkel)
    dx = math.cos(rad)
    dy = math.sin(rad)

    left = -flag_width / 2
    right = flag_width / 2
    top = flag_height / 2
    bottom = -flag_height / 2

    t_candidates = []
    if dx != 0:
        t_candidates.extend([left / dx, right / dx])
    if dy != 0:
        t_candidates.extend([top / dy, bottom / dy])

    t_candidates = [t for t in t_candidates if t > 0]
    t_min = min(t_candidates)

    x = dx * t_min
    y = dy * t_min
    return x, y

def berechne_farbe(faktor):
    """Interpoliert RGB-Werte für den Verlauf (0 = innen, 1 = außen)."""
    r = start_color[0] + (end_color[0] - start_color[0]) * faktor
    g = start_color[1] + (end_color[1] - start_color[1]) * faktor
    b = start_color[2] + (end_color[2] - start_color[2]) * faktor
    return (int(r), int(g), int(b))

def zeichne_strahl_mit_verlauf(start_winkel, end_winkel):
    """Zeichnet einen Strahl mit Farbverlauf von innen nach außen."""
    start_rad = math.radians(start_winkel)
    end_rad = math.radians(end_winkel)

    # Punkte am Rand
    start_rand = berechne_randpunkt(start_winkel)
    end_rand = berechne_randpunkt(end_winkel)

    # Punkte am Kreis
    innen_start = (math.cos(start_rad) * kreis_radius, math.sin(start_rad) * kreis_radius)
    innen_end = (math.cos(end_rad) * kreis_radius, math.sin(end_rad) * kreis_radius)

    # Strahl in Segmente teilen
    for step in range(gradient_steps):
        faktor = step / gradient_steps
        farbe = berechne_farbe(faktor)
        t.fillcolor(farbe)
        t.begin_fill()

        # Interpolierte Punkte für diesen Schritt
        p1 = (
            innen_start[0] + (start_rand[0] - innen_start[0]) * faktor,
            innen_start[1] + (start_rand[1] - innen_start[1]) * faktor
        )
        p2 = (
            innen_end[0] + (end_rand[0] - innen_end[0]) * faktor,
            innen_end[1] + (end_rand[1] - innen_end[1]) * faktor
        )
        p3 = (
            innen_end[0] + (end_rand[0] - innen_end[0]) * (faktor + 1/gradient_steps),
            innen_end[1] + (end_rand[1] - innen_end[1]) * (faktor + 1/gradient_steps)
        )
        p4 = (
            innen_start[0] + (start_rand[0] - innen_start[0]) * (faktor + 1/gradient_steps),
            innen_start[1] + (start_rand[1] - innen_start[1]) * (faktor + 1/gradient_steps)
        )

        goto(*p1)
        t.goto(*p2)
        t.goto(*p3)
        t.goto(*p4)
        t.goto(*p1)

        t.end_fill()

# ==========================
# Zeichnen mit Animation
# ==========================
winkel_pro_segment = 360 / (strahlen * 2)
aktueller_winkel = 0

for i in range(strahlen):
    start_winkel = aktueller_winkel
    end_winkel = aktueller_winkel + winkel_pro_segment
    zeichne_strahl_mit_verlauf(start_winkel, end_winkel)
    aktueller_winkel += 2 * winkel_pro_segment
    screen.update()
    time.sleep(animation_speed)  # Schnellere Animation

# Sonne
goto(0, -kreis_radius)
t.fillcolor(end_color)
t.begin_fill()
t.circle(kreis_radius)
t.end_fill()

screen.update()
screen.mainloop()  # Fenster bleibt offen, bis du es manuell schließt
