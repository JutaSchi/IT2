class Person:
    neste_id = 1

    def __init__(self, fornavn, etternavn, telefonnummer):
        self.id = Person.neste_id
        Person.neste_id += 1

        self.fornavn = fornavn
        self.etternavn = etternavn
        self.telefonnummer = telefonnummer
class Bankkonto:
    neste_kontonummer = 1000

    def __init__(self, person):
        self.kontonummer = Bankkonto.neste_kontonummer
        Bankkonto.neste_kontonummer += 1

        self.saldo = 0
        self.person = person

        print("Konto opprettet!")
        print("Eier:", person.fornavn, person.etternavn)
        print("Kontonummer:", self.kontonummer)
        print("Saldo:", self.saldo)

def kvittering(self, handling, belop):
    print("\n--- KVITTERING ---")
    print("Eier:", self.person.fornavn, self.person.etternavn)
    print("Kontonummer:", self.kontonummer)
    print("Handling:", handling)
    print("Beløp:", belop, "kr")
    print("Ny saldo:", self.saldo, "kr")
    print("-----------------")
