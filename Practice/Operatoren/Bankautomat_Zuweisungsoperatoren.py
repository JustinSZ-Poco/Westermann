"""x = 10
Aufgabe 11
x = x + 10
print(x)
x = x - 3
print(x)
x = x * 5
print(x)
x = x / 2
print(x)
x = x % 2
print(x)
"""
"""
Punkte = 0
print(Punkte)


while True:  # Endlosschleife
    print(f"Aktueller Punktestand: {Punkte}")
    eingabe = input("Gib W für +1, S für -1 oder Q zum Beenden ein: ").upper()

    if eingabe == "W":
        Punkte += 1
    elif eingabe == "S":
        Punkte -= 1
    elif eingabe == "Q":
        print("Programm beendet.")
        break  # Schleife verlassen
    else:
        print("Ungültige Eingabe!")
"""

Geld = 100
print("---------------------------------------------")
print("Konto")
print(f"Aktueller Kontostand: {Geld}$")
print("---------------------------------------------")
while True:
    Auswahl = input("Drücke 1 um Geld einzuzahlen, 2 um Geld abzuheben, 3 um den Vorgang abzubrechen")
    if Auswahl == "1":
        print("Einzahlen")
        SummePlus = input(("Gib die Summe an Geld an die sie einzahlen wollen"))
        Geld = Geld + int(SummePlus)
        print(f"Aktueller Kontostand: {Geld}$")
    elif Auswahl == "2":
        print("Auszahlen")
        SummeMinus = input("Gib die Summe an die sie abheben wollen")
        Geld = Geld - int(SummeMinus)
        print(f"Aktueller Kontostand: {Geld}$")
    elif Auswahl == "3":
        print("Bitte Karte nicht vergessen")
        print("---------------------------------------------")
        break
    else:
        print("Keine Gültige eingabe")


    #Kontoveränderung = input("Zahle Geld mit + ein oder hebe welches mit - ab")

    #if Kontoveränderung == "+":
        #Geld += 100




