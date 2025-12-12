Jahr = int(input("Jahr: "))

if Jahr % 4 == 0 and Jahr % 100 == 0 and Jahr % 400 == 0:
    print("Jahr ist ein Schaltjahr")
else:
    print("Jahr ist kein schaltjahr")