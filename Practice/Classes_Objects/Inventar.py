
class Inventar:
    def __init__(self, Gesamtgewicht=0):
        self.Gesamtgewicht = Gesamtgewicht
        self.items = []

    def Hinzufügen(self, item):
        self.items.append(item)
        self.Gesamtgewicht += item.Gewicht


class Item:
    def __init__(self, Name, Gewicht):
        self.Name = Name
        self.Gewicht = Gewicht


inventar = Inventar()
stein = Item("Stein", 5)

inventar.Hinzufügen(stein)
print(f"Gesamtgewicht: {inventar.Gesamtgewicht} kg")


