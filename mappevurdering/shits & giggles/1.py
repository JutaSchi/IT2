class Bankonto:
    def __init__(self, navn:str, etternavn:str, telefonummer:int ):
        self.navn = navn
        self.etternavn = etternavn
        self.telefon = telefonummer
        self.saldo=0

    def info(self):
        print(self.navn)
        print(self.etternavn)
        print(self.telefon)
        print(self.saldo)
    def ta_ut(self, beløp):
        if beløp<=0:
            print("saldoet nå være større en 0")
        elif beløp > self.saldo:
            print ("Du har for lite")
        else:
            self.saldo -=beløp

def main():
    person1 = Bankonto("Miriam", "Castillo", 12345678)
    person1.info()
    person1.ta_ut()
    

main()

def ta_ut(self, belop):
        if belop <= 0:
            print("Beløpet må være større enn 0")
        elif belop > self.saldo:
            print("Du har ikke nok penger")
        else:
            self.saldo -= belop
            print("Uttak gjennomført")