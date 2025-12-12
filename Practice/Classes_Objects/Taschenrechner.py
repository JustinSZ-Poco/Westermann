# Aufgabe 1 Klassen und Objekte

class Taschenrechner:
    def addieren(self, a, b):
        return a + b
    def substract(self, a, b):
        return a - b
    def multiply(self, a, b):
        return a * b
    def divide(self, a, b):
        return a / b

rechner = Taschenrechner()

while True:
    print("1. Addieren")
    print("2. Substracte")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")
    choice = input("Enter your choice")
    if choice == "1":
        a = float(input("Gib A an"))
        b = float(input("Gib B an"))
        print(rechner.addieren(a, b))
    if choice == "2":
        a = float(input("Gib A an"))
        b = float(input("Gib B an"))
        print(rechner.substract(a, b))
    if choice == "3":
        a = float(input("Gib A an"))
        b = float(input("Gib B an"))
        print(rechner.multiply(a, b))
    if choice == "4":
        a = float(input("Gib A an"))
        b = float(input("Gib B an"))
        print(rechner.divide(a, b))
    if choice == "5":
        break