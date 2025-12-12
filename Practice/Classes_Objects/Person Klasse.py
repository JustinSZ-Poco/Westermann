# Aufgabe 2

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def __str__(self):
        return f"Hallo ich heiße {self.name} und bin {self.age} Jahre alt"

person = Person("Poco", 1)
print(person)

