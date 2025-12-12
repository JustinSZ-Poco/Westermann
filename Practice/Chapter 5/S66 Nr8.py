#Seite 66 Aufgabe 8

def ermittle_groesste():
    zahl1 = int(input("Geben Sie die erste Zahl ein: "))
    zahl2 = int(input("Geben Sie die zweite Zahl ein: "))
    zahl3 = int(input("Geben Sie die dritte Zahl ein: "))
    zahl4 = int(input("Geben Sie die vierte Zahl ein: "))

    if zahl1 >= zahl2 and zahl1 >= zahl3 and zahl1 >= zahl4:
        print("Die größte Zahl ist " + str(zahl1))
    elif zahl2 >= zahl1 and zahl2 >= zahl3 and zahl2 >= zahl4:
        print("Die größte Zahl ist " + str(zahl2))
    elif zahl1 >= zahl2 and zahl1 >= zahl3 and zahl1 >= zahl4:
        print("Die größte Zahl ist " + str(zahl3))
    else:
        print("Die größte Zahl ist " + str(zahl4))

ermittle_groesste()
