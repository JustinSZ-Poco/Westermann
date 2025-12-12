#Chapter 4 Auftrag 1
#Tankkosten berechnen


Tankmenge = float(input("Geben sie bitte die Tankemnge in Liter ein"))
Preis = float(input("Geben sie bitte den Preis pro Liter in Euro ein"))

mul = Tankmenge * Preis
kosten = str(mul)
print((f"Die Tankkosten betragen {mul} Euro"))
