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
    def ta_ut(self):
        if self.saldo<=0:
            print("nei")

def main():
    person1 = Bankonto("Miriam", "Castillo", 12345678)
    person1.info()
    person1.ta_ut()


if __name__ == "__main__":
    main()

