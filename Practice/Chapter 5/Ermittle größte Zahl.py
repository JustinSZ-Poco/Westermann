
def ermittle_groesste():
    zahl1 = int(input("Geben Sie die erste Zahl ein: "))
    zahl2 = int(input("Geben Sie die zweite Zahl ein: "))
    zahl3 = int(input("Geben Sie die dritte Zahl ein: "))

    if zahl1 >= zahl2 and zahl1 >= zahl3:
        print("Die größte Zahl ist " + str(zahl1))
    elif zahl2 >= zahl1 and zahl2 >= zahl3:
        print("Die größte Zahl ist " + str(zahl2))
    else:
        print("Die größte Zahl ist " + str(zahl3))

ermittle_groesste()
