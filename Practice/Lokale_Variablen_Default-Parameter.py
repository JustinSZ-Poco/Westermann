from itertools import count


def power (base, exponent):
    a = base ** exponent
    print(a)

power(5,2)

def print_messages(msg, times=3):
    for i in range(times):
        print(msg)
print_messages("Hello World")


def runnig_total():
    global a
    a += 1
    return a

runnig_total()

a = 10