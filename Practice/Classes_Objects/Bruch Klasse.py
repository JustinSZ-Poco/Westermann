# Aufgabe 3
class Bruch:
    def divide(self, a, b):
        return a / b

a = float(input("Enter a number: "))
b = float(input("Enter another number: "))

if b == 0:
    print("Ungültige Eingabe")
else:
    rechner = Bruch()  # Objekt erstellen
    print(rechner.divide(a, b))  # Methode aufrufen
