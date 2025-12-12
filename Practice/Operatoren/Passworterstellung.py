print("Passworterstellung")
Passwort = input("Gibt ein Passwort ein: ")
NeW = ["@","ü","ö","ä","ß"] # NeW = Nicht erlaubte Wörter
print(Passwort)


# Prüfen, ob eines der verbotenen Zeichen im Passwort ist
if any(zeichen in Passwort for zeichen in NeW):
    print("Passwort darf diese Zeichen nicht enthalten!")
else:
    print("Passwort ist erlaubt.")
