#Seite 67 Aufgabe 10
def bankautomat():
   print("Bildschirmausgabe (Startmenü)")
   print("Wählen Sie bitte einen Betrag aus dem Menü aus und geben Sie die entsprechende Zahl ein.")
   print("Auswahlmenü")
   print("1. Auszahlung 100,- Euro")
   print("2. Auszahlung 200,- Euro")
   print("3. Auszahlung 500,- Euro")
   print("4. anderer Betrag")
   while True:
       try:
           eingabe = int(input("Eingabe: "))
           if eingabe == 1:
               print("Sie bekommen 100,- Euro ausgezahlt. Wir wünschen Ihnen noch einen schönen Tag.")
               break
           elif eingabe == 2:
               print("Sie bekommen 200,- Euro ausgezahlt. Wir wünschen Ihnen noch einen schönen Tag.")
               break
           elif eingabe == 3:
               print("Sie bekommen 500,- Euro ausgezahlt. Wir wünschen Ihnen noch einen schönen Tag.")
               break
           elif eingabe == 4:
# Bildschirmausgabe (Eingabeaufforderung)
               print("Geben Sie einen Betrag zwischen 10,- und 1000,- Euro ein!")
               betrag = int(input("Betrag: "))
               if 10 <= betrag <= 1000 and betrag % 10 == 0:
                   print(f"Sie bekommen {betrag},- Euro ausgezahlt. Wir wünschen Ihnen noch einen schönen Tag.")
                   break
               else:
                   print("Fehler: Ungültiger Betrag. Bitte Betrag zwischen 10,- und 1000,- Euro im 10er-Schritt eingeben.")
           else:
               print("Fehler: Ungültige Menüauswahl. Bitte geben Sie 1, 2, 3 oder 4 ein.")
       except ValueError:
           print("Fehler: Ungültige Eingabe. Bitte geben Sie eine Zahl ein.")
if __name__ == "__main__":
   bankautomat()