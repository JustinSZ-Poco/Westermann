#Seite 65 Aufgabe 1

bestellwert = float(input("Bestellwert in Euro eingeben: "))
if bestellwert >= 100.00:
   rechnungsbetrag = bestellwert
   print(f"Rechnungsbetrag: {rechnungsbetrag:.2f} Euro (Versandkostenfrei)")
else:
   versandkosten = 5.50
   rechnungsbetrag = bestellwert + versandkosten
   print(f"Rechnungsbetrag: {rechnungsbetrag:.2f} Euro (Inklusive 5.50 Euro Versandkosten)")