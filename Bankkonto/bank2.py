from decimal import Decimal, InvalidOperation

class Person:
    neste_id = 1

    def __init__(self, fornavn, etternavn, telefonnummer):
        self.id = Person.neste_id
        Person.neste_id += 1

        self.fornavn = fornavn
        self.etternavn = etternavn
        self.telefonnummer = telefonnummer

    def vis_info(self):
        return f"{self.fornavn} {self.etternavn}, telefon: {self.telefonnummer}"


class Bankkonto:
    neste_kontonummer = 1000

    def __init__(self, eier):
        self.eier = eier

        self.kontonummer = Bankkonto.neste_kontonummer
        Bankkonto.neste_kontonummer += 1

        self._saldo = Decimal("0.00")

        print("Bankkonto opprettet!")
        print(self.vis_info())

    @property
    def saldo(self):
        return self._saldo

    def sett_inn(self, belop):
        belop = Decimal(str(belop))

        if not belop.is_finite() or belop <= 0:
            print("Feil: Beløpet må være større enn 0.")
            return False

        self._saldo += belop

        print(f"Du satte inn {belop:.2f} kr.")
        print(f"Ny saldo: {self._saldo:.2f} kr.")
        return True

    def ta_ut(self, belop):
        belop = Decimal(str(belop))

        if not belop.is_finite() or belop <= 0:
            print("Feil: Beløpet må være større enn 0.")
            return False

        if belop > self._saldo:
            print("Feil: Ikke nok penger på kontoen.")
            return False

        self._saldo -= belop

        print(f"Du tok ut {belop:.2f} kr.")
        print(f"Ny saldo: {self._saldo:.2f} kr.")
        return True

    def vis_info(self):
        return (
            f"Eier: {self.eier.vis_info()}\n"
            f"Kontonummer: {self.kontonummer}\n"
            f"Saldo: {self._saldo:.2f} kr."
        )


