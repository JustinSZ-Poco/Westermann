# Chapter 4 Aufgabe 7
#BMI Rechner


gewicht = float(input("Bitte geben Sie Ihr Gewicht in kg ein: "))
groesse = float(input("Bitte geben Sie Ihre Größe in Metern ein (z.B. 1.75): "))

bmi = gewicht / (groesse ** 2)

print(f"Ihr BMI beträgt: {bmi:.2f}")
