import time    # Importiert das 'time'-Modul, um Pausen im Spiel einzubauen (z.B. für "Nachdenkzeit" des Computers)
import random  # Importiert das 'random'-Modul, um zufällige Züge für den Computer zu generieren

# Einleitung
def willkommen():
    # Diese Funktion begrüßt die Spieler und zeigt den Spieltitel an.
    print("Herzlich Willkommen bei...")
    time.sleep(2) # Wartet 2 Sekunden, um den Effekt zu verstärken
    print("----Tik--Tak--Toe----")

willkommen() # Ruft die Begrüßungsfunktion direkt beim Start des Skripts auf

# Spielfeld erstellen
def spielfeld_reset():
    # Diese Funktion erstellt ein neues, leeres Spielfeld.
    # Es ist eine Liste, wobei Index 0 ungenutzt bleibt,
    # und die Felder 1-9 den Zahlen auf der Tastatur entsprechen.
    # Initial sind die Felder mit ihren Nummern belegt, damit der Spieler weiß, welche Felder wählbar sind.
    return [" ", # Index 0 wird nicht verwendet, um die Feldnummern 1-9 direkt zu mappen
            "1", "2", "3",
            "4", "5", "6",
            "7", "8", "9"]

def spielfeld_ausgeben(spielfeld):
    # Diese Funktion nimmt das aktuelle Spielfeld (als Liste) entgegen und gibt es in einem lesbaren Format aus.
    # Sie formatiert die Liste zu einem 3x3-Gitter.
    print(spielfeld[1] + "|" + spielfeld[2] + "|" + spielfeld[3]) # Erste Reihe
    print(spielfeld[4] + "|" + spielfeld[5] + "|" + spielfeld[6]) # Zweite Reihe
    print(spielfeld[7] + "|" + spielfeld[8] + "|" + spielfeld[9]) # Dritte Reihe

def spieler_eingabe(symbol, spielfeld):
    # Diese Funktion verarbeitet die Eingabe eines menschlichen Spielers.
    # 'symbol' ist 'X' oder 'O', 'spielfeld' ist die aktuelle Spielfeld-Liste.
    while True: # Eine Schleife, die so lange läuft, bis eine gültige Eingabe erfolgt ist.
        try:
            # Versucht, die Benutzereingabe in eine Ganzzahl umzuwandeln.
            eingabe = int(input(f"Spieler {symbol}, bitte Feld eingeben: "))
            # Überprüft, ob die Eingabe zwischen 1 und 9 liegt.
            if 1 <= eingabe <= 9:
                # Überprüft, ob das gewählte Feld noch frei ist (d.h. noch eine Zahl enthält).
                if spielfeld[eingabe] in "123456789":
                    spielfeld[eingabe] = symbol # Wenn frei, wird das Feld mit dem Spielersymbol belegt.
                    return # Die Funktion beendet sich, da der Zug gültig war.
                else:
                    print("Feld ist schon belegt.") # Fehlermeldung, wenn das Feld schon belegt ist.
            else:
                print("Bitte Zahl 1–9 eingeben.") # Fehlermeldung, wenn die Zahl außerhalb des Bereichs liegt.
        except ValueError:
            # Fängt Fehler ab, wenn der Benutzer keine gültige Zahl eingibt (z.B. Text).
            print("Ungültige Eingabe.")

def computer_zug(symbol, spielfeld):
    # Diese Funktion simuliert den Zug des Computers.
    # 'symbol' ist 'X' oder 'O', 'spielfeld' ist die aktuelle Spielfeld-Liste.
    print(f"\nComputer ({symbol}) macht seinen Zug...")
    time.sleep(1) # Kurze Pause, um den Eindruck eines "Denkens" zu erwecken.

    # Erstellt eine Liste aller Felder, die noch frei sind.
    # Ein Feld ist frei, wenn sein Inhalt noch eine Zahl (1-9) ist.
    freie_felder = [i for i in range(1, 10) if spielfeld[i] in "123456789"]
    wahl = random.choice(freie_felder) # Wählt zufällig ein freies Feld aus.
    spielfeld[wahl] = symbol # Belegt das zufällig gewählte Feld mit dem Computersymbol.
    print(f"Computer setzt auf Feld {wahl}") # Informiert den Spieler über den Computerzug.

def gewinn_pruefen(symbol, spielfeld):
    # Diese Funktion überprüft, ob der Spieler mit 'symbol' gewonnen hat.
    # 'symbol' ist 'X' oder 'O', 'spielfeld' ist die aktuelle Spielfeld-Liste.
    # Definiert alle möglichen Gewinnkombinationen (Reihen, Spalten, Diagonalen).
    kombos = [
        [1, 2, 3], [4, 5, 6], [7, 8, 9], # Horizontale Reihen
        [1, 4, 7], [2, 5, 8], [3, 6, 9], # Vertikale Reihen
        [1, 5, 9], [3, 5, 7]             # Diagonale Reihen
    ]
    # Geht jede Gewinnkombination durch.
    for k in kombos:
        # Überprüft, ob alle drei Felder in der aktuellen Kombination mit dem 'symbol' belegt sind.
        if spielfeld[k[0]] == symbol and spielfeld[k[1]] == symbol and spielfeld[k[2]] == symbol:
            return True # Wenn eine Gewinnkombination gefunden wird, gibt die Funktion True zurück.
    return False # Wenn keine Gewinnkombination gefunden wird, gibt die Funktion False zurück.

def unentschieden_pruefen(spielfeld):
    # Diese Funktion überprüft, ob das Spiel unentschieden ist (alle Felder belegt, kein Gewinner).
    # 'spielfeld' ist die aktuelle Spielfeld-Liste.
    # Sie prüft, ob KEIN Feld mehr eine Zahl (1-9) enthält, d.h. alle Felder sind belegt.
    return all(spielfeld[i] not in "123456789" for i in range(1, 10))

def spiel_starten():
    # Dies ist die Hauptfunktion, die eine einzelne Tic-Tac-Toe-Partie steuert.
    spielfeld = spielfeld_reset()  # Erstellt ein brandneues Spielfeld für die neue Runde.

    spieler_x = "X" # Definiert das Symbol für Spieler X
    spieler_o = "O" # Definiert das Symbol für Spieler O (hier der Computer)
    aktueller_spieler = spieler_x # Spieler X beginnt immer.

    while True: # Die Schleife für den Spielverlauf, die so lange läuft, bis das Spiel endet (Sieg oder Unentschieden).
        spielfeld_ausgeben(spielfeld) # Zeigt das aktuelle Spielfeld an.

        # Überprüft, wer am Zug ist.
        if aktueller_spieler == spieler_x:
            spieler_eingabe(aktueller_spieler, spielfeld) # Wenn Spieler X, ruft die Funktion für die Spielereingabe auf.
        else:
            computer_zug(aktueller_spieler, spielfeld) # Wenn Spieler O (Computer), ruft die Funktion für den Computerzug auf.

        # Nach jedem Zug wird überprüft, ob jemand gewonnen hat.
        if gewinn_pruefen(aktueller_spieler, spielfeld):
            spielfeld_ausgeben(spielfeld) # Zeigt das finale Spielfeld an.
            print(f"\n{aktueller_spieler} hat gewonnen!") # Gibt den Gewinner bekannt.
            break # Beendet die Spielverlaufs-Schleife.

        # Wenn niemand gewonnen hat, wird geprüft, ob es ein Unentschieden ist.
        if unentschieden_pruefen(spielfeld):
            spielfeld_ausgeben(spielfeld) # Zeigt das finale Spielfeld an.
            print("\nUnentschieden!") # Gibt bekannt, dass es ein Unentschieden ist.
            break # Beendet die Spielverlaufs-Schleife.

        # Wenn das Spiel weder gewonnen noch unentschieden ist, wird der Spieler gewechselt.
        # Dies ist eine Kurzform: Wenn aktueller_spieler X ist, wird er zu O; sonst zu X.
        aktueller_spieler = spieler_o if aktueller_spieler == spieler_x else spieler_x

# Spiel wiederholen
while True: # Diese äußere Schleife ermöglicht es, das Spiel mehrmals hintereinander zu spielen.
    spiel_starten() # Ruft die Funktion auf, die eine komplette Spielrunde startet und beendet.
    # Fragt den Benutzer, ob er noch einmal spielen möchte.
    weiter = input("\nNochmal spielen? (j/n): ").lower() # .lower() wandelt die Eingabe in Kleinbuchstaben um.
    if weiter != "j": # Wenn die Eingabe nicht "j" (für ja) ist, wird das Spiel beendet.
        print("Danke fürs Spielen! Bis bald!")
        break # Beendet die äußere Schleife und damit das gesamte Programm.

    print("\nStarte neues Spiel...\n") # Kurze Nachricht, bevor ein neues Spiel beginnt.
    time.sleep(1) # Kurze Pause, bevor das neue Spiel startet.