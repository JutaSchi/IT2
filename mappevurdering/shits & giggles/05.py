# Lag en klasse Bankkonto med eier, privat saldo, innskudd, uttak, saldooversikt og en klassevariabel som teller antall kontoer.
class Bankkonto:

    antall_kontoer = 0

    def __init__(self, eier, saldo):
        self.eier = eier
        self.__saldo = saldo

        Bankkonto.antall_kontoer += 1

    def sett_inn(self, belop):
        if belop > 0:
            self.__saldo += belop
            print("Innskudd gjennomført.")
        else:
            print("Beløpet må være positivt.")

    def ta_ut(self, belop):
        if belop <= 0:
            print("Beløpet må være positivt.")

        elif belop > self.__saldo:
            print("Du har ikke nok penger.")

        else:
            self.__saldo -= belop
            print("Uttak gjennomført.")

    def hent_saldo(self):
        return self.__saldo

    @classmethod
    def hent_antall_kontoer(cls):
        return cls.antall_kontoer


# Opprett kontoer
konto1 = Bankkonto("Emma", 5000)
konto2 = Bankkonto("Jonas", 2500)

# Test konto 1
konto1.sett_inn(1000)
konto1.ta_ut(500)

# Test konto 2
konto2.sett_inn(500)
konto2.ta_ut(1000)

print(konto1.eier, konto1.hent_saldo())
print(konto2.eier, konto2.hent_saldo())

print("Antall kontoer:", Bankkonto.hent_antall_kontoer())