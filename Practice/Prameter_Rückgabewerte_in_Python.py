def add(a, b):
    return a+b
a = 1
b = 2
print(add(a, b))


def is_even(n):
    if n % 2 == 0:
        return "Die Zahl ist gerade"
    else:
        return "Die Zahl ist ungerade"

n = 1
print(is_even(n))


def fahrenheit_to_celsius(f):
    return (f - 32) * 5 / 9

print(fahrenheit_to_celsius(60))

def max_of_tree(a, b, c):
    return max(a, b, c)
a = 1
b = 2
c = 55
print(max_of_tree(a, b, c))


def count_vowel(text):
    vowels = ['a', 'e', 'i', 'o', 'u']
    count = 0
    for char in text:
        if char in vowels:
            count += 1

    print(count)

count_vowel("Hello World")