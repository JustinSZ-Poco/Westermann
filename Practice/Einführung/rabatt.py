
betrag = 120

if betrag >= 100:
    print("Sie erhalten 10% Rabatt")
    rabatt = betrag * 0.10
else:
    print("Sie erhalten keinen Rabatt")
    rabatt = 0

print("Rabattbetrag:", rabatt)
print("Endbetrag:", betrag - rabatt)
