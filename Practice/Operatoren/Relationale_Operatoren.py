
zahl1 = float(input("Gib die erste Zahl ein: "))
zahl2 = float(input("Gib die zweite Zahl ein: "))

# Vergleiche durchführen
print(f"{zahl1} == {zahl2} : {zahl1 == zahl2}")
print(f"{zahl1} != {zahl2} : {zahl1 != zahl2}")
print(f"{zahl1} <  {zahl2} : {zahl1 < zahl2}")
print(f"{zahl1} <= {zahl2} : {zahl1 <= zahl2}")
print(f"{zahl1} >  {zahl2} : {zahl1 > zahl2}")
print(f"{zahl1} >= {zahl2} : {zahl1 >= zahl2}")


zahl = float(input("Gib eine Zahl ein: "))

if 1 <= zahl <= 100:
    print(f"Die Zahl {zahl} liegt im Bereich 1 bis 100.")
else:
    print(f"Die Zahl {zahl} liegt NICHT im Bereich 1 bis 100.")


