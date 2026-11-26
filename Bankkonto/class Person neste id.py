class Person:
    neste_id = 1

    #def __init__(self, fornavn, etternavn, telefonnummer):
#        self.id = Person.neste_id
#        Person.neste_id += 1
#        self.fornavn = fornavn
#        self.etternavn = etternavn
#        self.telefonnummer = telefonnummer
   


class Bankkonto:
    neste_kontonummer = 1000

    def __init__(self, eier):
        self.eier = eier

        self.kontonummer = Bankkonto.neste_kontonummer
        Bankkonto.neste_kontonummer += 1
        self._saldo = 0
        print("Bankkonto opprettet!")
        print(self.vis_info())
    def BSUKonto(self, maks_beløp, totalt_innskudd_i_år):
        self.maks_beløp=maks_beløp
        self.totalt_innskudd_i_år=totalt_innskudd_i_år
        
        
        
#Forklare kosntruktører til X python vurdering
