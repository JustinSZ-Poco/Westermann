#Chapter 4 Auftrag 2
#Tankkosten mit funktion


def starte_Tankkostenberechnung():
    print("---------------------")
    print("Berechnung der Tankkosten")
    print("---------------------")
    menge = float(input("Bitte geben Sie Tankmenge in Litern ein: "))
    preis = float(input("Bitte geben Sie Tankkosten ein: "))
    Kosten = menge * preis
    print(f"Die Tankkosten betragen {Kosten} Euro")


def main():
    while True:
        starte_Tankkostenberechnung()
        weiter = input("Noch einmal berechnen? (j/n): ")
        if weiter != "j":
            print("Programm beendet.")
            break

main()


