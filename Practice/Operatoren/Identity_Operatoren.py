Liste1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
Liste2 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print(Liste1 == Liste2)
print(Liste1 is Liste2)


# Eine Liste erstellen
liste_a = [1, 2, 3]

# Zweite Variable zeigt auf dieselbe Liste
liste_b = liste_a

# Identität prüfen
print("liste_a is liste_b:", liste_a is liste_b)       # True, beide zeigen auf dasselbe Objekt
print("liste_a is not liste_b:", liste_a is not liste_b)  # False, weil sie identisch sind

# Änderung über eine Variable
liste_a.append(4)

# Beide Variablen ausgeben
print("liste_a:", liste_a)
print("liste_b:", liste_b)

# Erklärung:
# 'is' prüft, ob beide Variablen auf dasselbe Objekt im Speicher zeigen.
# Da liste_b = liste_a gesetzt wurde, teilen sie sich dieselbe Referenz.
# Deshalb wirkt sich jede Änderung auf beide aus.
