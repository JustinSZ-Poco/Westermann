Preis_Kaffe = 2.60
Preis_Espresso = 3.00
Preis_Latte = 3.20
Preis_Schokolade = 2
Preis_Matcha = 4

Liste1 = ["1", "2", "3", "4", "5", "6", ]

print("--------------------------------------------")
print("Herrzlich Willkommen")
print("Menu")
print(f"Nr.1 Kaffe {Preis_Kaffe}$")
print(f"Nr.2 Espresso{Preis_Espresso}$")
print(f"Nr.3 Latte{Preis_Latte}$")
print(f"Nr.4 Schokolade{Preis_Schokolade}$")
print(f"Nr.5 Matcha{Preis_Matcha}$")
print("--------------------------------------------")
print("Was möchtest du bestellen")
print("Press 6 to exit")
while True:
    Auswahl = input("Gib eine Nummer vom Menu ein")
    if Auswahl == "1":
        print(f"Ein Kaffe das macht {Preis_Kaffe}$")
    elif Auswahl == "2":
        print(f"Ein Espresso dsa macht {Preis_Espresso}$")
    elif Auswahl == "3":
        print(f"Ein Latte das macht {Preis_Latte}$")
    elif Auswahl == "4":
        print(f"Eine Schokolade das macht {Preis_Schokolade}$")
    elif Auswahl == "5":
        print(f"Eine Matcha das macht {Preis_Matcha}$")
    elif Auswahl not in Liste1:
        print("Ungültige eingabe")
    elif Auswahl == "6":
        break