#Seite 65 Aufgabe 3
netto_umsatz = float(input("Nettoumsatz in Euro eingeben: "))
schwellenwert = 70000.00
bonus_prozentsatz = 0.05
if netto_umsatz > schwellenwert:
    bonus = netto_umsatz * bonus_prozentsatz
    print(f"Bonus in Euro: {bonus:.2f}")
else:
    print("Der Kunde hat den erforderlichen Umsatz für einen Bonus nicht erreicht.")