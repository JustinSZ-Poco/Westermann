class Bankkonto:
    def __init__(self, Name, Balance):
        self.Name = Name
        self.Balance = Balance


    def Einzahlen(self, betrag):
        self.Balance += betrag
        print(f"{betrag}$ eingezahlt. Kontostand {self.Balance}")

    def Abheben(self, betrag):
        if betrag <= self.Balance:
            self.Balance -= betrag
            print(f"{betrag}$ abgehoben. Kontostand {self.Balance}")
        else:
            print("Nicht genung Guthaben!")

    def __str__(self):
        return f"Kontoinhaber {self.Name}, Kontostand {self.Balance}"


Konto1 = Bankkonto("Justin", 1000)
print(Konto1)
Konto1.Einzahlen(100)
Konto1.Abheben(100)
