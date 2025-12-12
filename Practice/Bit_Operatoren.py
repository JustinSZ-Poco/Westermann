
# Zwei feste Integer-Werte
a = 5   # Binär: 0101
b = 3   # Binär: 0011

print(f"Zahlen: a = {a}, b = {b}")
print(f"Binär:  a = {bin(a)}, b = {bin(b)}")
print("--------------------------------")

# Bit-Operationen
print(f"a & b  (AND)  = {a & b}   -> {bin(a & b)}")
print(f"a | b  (OR)   = {a | b}   -> {bin(a | b)}")
print(f"a ^ b  (XOR)  = {a ^ b}   -> {bin(a ^ b)}")
print(f"~a     (NOT)  = {~a}      -> {bin(~a)}")
print(f"a << 1 (Shift Left)  = {a << 1} -> {bin(a << 1)}")
print(f"a >> 1 (Shift Right) = {a >> 1} -> {bin(a >> 1)}")
