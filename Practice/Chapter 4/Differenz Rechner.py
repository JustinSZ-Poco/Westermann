#Chapter 4 Aufgabe 1
#Differenzrechnung


def berechne_differenz():
    print("Berechnung der Differenz zweier Zahlen")
    zahl1 = float(input("Bitte geben Sie die erste Zahl ein: "))
    zahl2 = float(input("Bitte geben Sie die zweite Zahl ein: "))
    differenz = zahl1 - zahl2
    print(f"Die Differenz zwischen {zahl1} und {zahl2} beträgt {differenz:.2f}")

berechne_differenz()
