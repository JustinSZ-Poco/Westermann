# Chapter Fibonacci Aufgabe

fib = [1, 2]

n = int(input("Wie viele Zahlen sollen berechnet werden?"))


for i in range(2, n):  # Beginnt bei 2, weil 0 und 1 schon da sind
    neue_zahl = fib[-1] + fib[-2]  # Summe der letzten beiden Zahlen
    fib.append(neue_zahl)          # Neue Zahl zur Liste hinzufügen

print(f"Die ersten {n} Fibonacci-Zahlen: {fib}")
