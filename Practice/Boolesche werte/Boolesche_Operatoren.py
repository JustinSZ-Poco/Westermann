# Aufgabe 17
"""
Student = input("Bist du ein Student y or n ?")
Semesterticket = input("Hast du ein Semesterticket y or n ?")

if Student == "y" and Semesterticket == "y":
    print("Du darfst Kostenlos fahren")
elif not Semesterticket == "y" and not Student == "y":
    print("Du musst bezahlen")
else:
    print("Du musst bezahlen")
"""
print("--------------------------------")
print("Anmelden")
passwort = input("Passwort ?")
Benutzer = input("Benutzer ?")

if passwort == "1234" and Benutzer == "12":
    print("Wilkommen")
else:
    print("Falsches passwort oder Benutzer")