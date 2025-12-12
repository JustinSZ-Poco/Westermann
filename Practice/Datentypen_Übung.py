# Datentypen Übung

# Aufgabe 1
var1_int = 10
var2_float = 3.14
var3_str = "Siemens"
var4_bool = True

print("Aufgabe 1")
print(var1_int)
print(var2_float)
print(var3_str)
print(var4_bool)

# Aufgabe 2
print("Aufgabe 2")
Name = input("Was ist ein Name? ")
Nachname = input("Was ist ein Nachname? ")
Alter = input("Was ist ein Alter? ")
Körpergröße = input("Wie groß bist du? ")

print(f"Hallo, {Name} {Nachname}",f" du bist {Alter} Jahre alt und {Körpergröße}cm groß.")

# Aufgabe 3
print("Aufgabe 3")
Geld = int("5")
Preis = float("3.50")
Bezahlung = str("Bar")
Kaufen = True
liste_Numero_Uno = [Geld, Preis, Bezahlung, Kaufen]
for element in liste_Numero_Uno:
    print(f"Wert: {element}, Typ: {type(element).__name__}")

print("Aufgabe 4")

"""
------------------------------------------------------------------------------------------
Mutable Datentypen
Objekte, deren Inhalt nach der Erstellung verändert werden kann.
Beispiele in Python:
list, set, dict
Du kannst Elemente hinzufügen, entfernen oder ändern, ohne ein neues Objekt zu erzeugen.

meine_liste = [1, 2, 3]
meine_liste.append(4)  # Liste wird verändert
print(meine_liste)  # [1, 2, 3, 4]
------------------------------------------------------------------------------------------
Immutable Datentypen
Objekte, deren Inhalt nach der Erstellung nicht verändert werden kann.
Beispiele in Python:
Int, float, str, tuple
Jede „Änderung“ erzeugt ein neues Objekt.

text = "Hallo"
text = text + " Welt"  # Erzeugt einen neuen String
print(text)  # "Hallo Welt"
------------------------------------------------------------------------------------------
"""

