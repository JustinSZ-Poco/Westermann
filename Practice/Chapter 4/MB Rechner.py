#Chapter 4 Aufgabe 8
#MB Rechner





bytes_wert = float(input("Bitte geben Sie die Größe in Bytes ein: "))

mb = bytes_wert / 1_000_000      # Megabyte (dezimal)
mib = bytes_wert / 1_048_576     # Mebibyte (binär)

print(f"{bytes_wert} Bytes entsprechen:")
print(f"{mb:.2f} MB (Megabyte)")
print(f"{mib:.2f} MiB (Mebibyte)")
