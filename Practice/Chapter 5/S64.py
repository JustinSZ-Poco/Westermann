#S.64
def main():
    menue_anzeigen()

def menue_anzeigen():
    print("========================")
    print(" Menü")
    print("========================")
    print(" 1. Aufgabe: 1")
    print(" 2. Aufgabe: 2")
    eingabe = int(input(("Geben Sie eine Zahl ein: ")))
    print("\n")
    if eingabe == 1:
        aufgabe1()
    elif eingabe == 2:
        aufgabe2()
    elif eingabe < 1 or eingabe > 2:
        print("Zahl nicht im Bereich!")
        print("Geben Sie eine Zahl von 1 bis 10 ein.")

def aufgabe1( ):
    print("------- Aufgabe1 -------")

def aufgabe2( ):
    print("------- Aufgabe2 -------")

main()                      #Ausführen des Programmms