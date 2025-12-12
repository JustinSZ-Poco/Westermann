#S.62
#S.62
def eingabe_zahl(auswahl):
    if auswahl == 1:
        print("Es wurde eine 1 eingeben.")
    if auswahl == 2:
        print("Es wurde eine 2 eingeben.")
    if auswahl == 3:
        print("Es wurde eine 3 eingeben.")
    if auswahl < 1 or auswahl > 3:
        print("Es wurde keine 1, 2 oder 3 eingegeben.")
eingabe_zahl(2)                  #Ausführung des Programms

#S.63
def eingabe_zahl(auswahl):
    if auswahl == 1:
        print("Es wurde eine 1 eingeben.")
    elif auswahl == 2:
        print("Es wurde eine 2 eingeben.")
    elif auswahl == 3:
        print("Es wurde eine 3 eingeben.")
    elif auswahl < 1 or auswahl > 3:
        print("Es wurde keine 1, 2 oder 3 eingegeben.")
eingabe_zahl(2)                   #Ausführung des Programms