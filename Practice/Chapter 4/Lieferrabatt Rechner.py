#Chapter 4 Aufgabe 6
#Lieferrabatt Rechner

Listenpreis = float(input("Gib den Listenpreis ein:"))
Rabatt = float(input("Gib den Rabatt ein:"))
endpreis = Listenpreis - (Listenpreis * Rabatt / 100)

print(endpreis)
