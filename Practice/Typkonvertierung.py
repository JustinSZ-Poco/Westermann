# Aufgabe 5

zahlen_dict = {
    "null": 0,
    "eins": 1,
    "zwei": 2,
    "drei": 3,
    "vier": 4,
    "fünf": 5,
    "sechs": 6,
    "sieben": 7,
    "acht": 8,
    "neun": 9,
    "zehn": 10
}


Zahl = input("Gib eine Zahl als Text ein: ")
if Zahl in zahlen_dict:
    wert = float(zahlen_dict[Zahl])  # Umwandlung in float
    print(f"Deine Zahl als Float: {wert}")
else:
    print("Diese Zahl kenne ich nicht!")

mul = wert * 2
print(mul)

