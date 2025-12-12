print("----Aufgabe 4---")
anlagebetrag = float(input("Anlagebetrag: "))
print(anlagebetrag)
if anlagebetrag <= 5000.00:
    zinsen = anlagebetrag * 0.02
    print(anlagebetrag, "* 0.02 =", zinsen)
    print(f"Bei einem Anlagebetrag von {anlagebetrag:.2f} betragen die Zinsen pro Jahr {zinsen:.2f}.")
elif 5000.00 < anlagebetrag <= 10000.00:
    zinsen = anlagebetrag * 0.0225
    print(anlagebetrag, "* 0.0225 =", zinsen)
    print(f"Bei einem Anlagebetrag von {anlagebetrag:.2f} betragen die Zinsen pro Jahr {zinsen:.2f}.")
elif 10000.00 < anlagebetrag <= 50000.00:
    zinsen = anlagebetrag * 0.025
    print(anlagebetrag, "* 0.025 =", zinsen)
    print(f"Bei einem Anlagebetrag von {anlagebetrag:.2f} betragen die Zinsen pro Jahr {zinsen:.2f}.")
else:
    zinsen = anlagebetrag * 0.0275
    print(anlagebetrag,"* 0.0275 =",zinsen)
    print(f"Bei einem Anlagebetrag von {anlagebetrag:.2f} betragen die Zinsen pro Jahr {zinsen:.2f}.")

print("\n----Aufgabe 5----")
stunden = int(input("Stunden: "))
stundenlohn = float(input("Stundenlohn: "))
if stunden > 35:
    bruttolohn = (stunden - 35) * 0.5
else:
    bruttolohn = stunden * stundenlohn
if stunden > 80 or stundenlohn > 50:
    print("Ungültige Eingabe")

print("\n----Aufgabe 6----")
while True:
    eingabe = input("Zahl (oder 'q' zum Beenden): ")
    if eingabe.lower() == "q":
        print("Programm beendet.")
        break
    def logische_operatoren():
        print("Wähle einen logischen Operator aus:")
        print("UND: ", 1)
        print("ODER: ", 2)
        print("NAND: ", 3)
        print("XOR: ", 4)
    logische_operatoren()
    auswahl = int(input("Auswahl: "))
    def auswahl1():
        if auswahl == 1:
            print("Gib die Werte für x und y ein:")
            x = int(input("X: "))
            y = int(input("Y: "))
            if x != 0 and x != 1 or y != 0 and y != 1:
                print("Ungültige eingabe! Gib entweder 0 oder 1 ein")
                auswahl1()
            if  x == 0 and y == 0:
                print("Das Ergebnis ist 0")
            else:
                print("Das Ergebnis ist 1")
    auswahl1()
    def auswahl2():
        if auswahl == 2:
            print("Gib die Werte für x und y ein:")
            x = int(input("X: "))
            y = int(input("Y: "))
            if x != 0 and x != 1 or y != 0 and y != 1:
                print("Ungültige eingabe! Gib entweder 0 oder 1 ein")
                auswahl2()
            if x == 1 and y == 1:
                print("Das Ergebnis ist 1")
            else:
                print("Das Ergebnis ist 0")
    auswahl2()
    def auswahl3():
        if auswahl == 3:
            print("Gib die Werte für x und y ein:")
            x = int(input("X: "))
            y = int(input("Y: "))
            if x != 0 and x != 1 or y != 0 and y != 1:
                print("Ungültige eingabe! Gib entweder 0 oder 1 ein")
                auswahl3()
            if x == 1 and y == 1:
                print("Das Ergebnis ist 0")
            else:
                print("Das Ergebnis ist 1")
    auswahl3()
    def auswahl4():
        if auswahl == 4:
            print("Gib die Werte für x und y ein:")
            x = int(input("X: "))
            y = int(input("Y: "))
            if x != 0 and x != 1 or y != 0 and y != 1:
                print("Ungültige eingabe! Gib entweder 0 oder 1 ein")
                auswahl4()
            if x == 1 and y == 0 or x == 0 and y == 1:
                print("Das Ergebnis ist 1")
            else:
                print("Das Ergebnis ist 0")
    auswahl4()