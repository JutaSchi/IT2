from decimal import Decimal, InvalidOperation
class Bankkonto:
    """"Bankkonto passer på at man ikke har
    Kontoeier er eieren
    nummeret er et unikt tall som er kontonummeret
    saldo er hvor mye penger personen har
    sett inn passer på at beløpet er ikke under 0 og ta ut passer på at man ikke tar ut for mye sånn at man havner i minus"""
    neste_kontonummer=1000
    def __init__(self, kontoEier):
        self.kontoEier=kontoEier
        self.kontonummer= Bankkonto.neste_kontonummer
        Bankkonto.neste_kontonummer += 1
        self.saldo=0
        
    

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
                print("Error: Beløpet må være større enn 0.")
                return False
    
            if belop > self._saldo:
                print("Ikke nok penger på kontoen.")
                return False
    
            self._saldo -= belop
    
            print(f"Du tok ut {belop:.2f} kr.")
            print(f"Ny saldo: {self._saldo:.2f} kr.")
            return True
     
    def hent_saldo(self):
        return(
            f"Saldo: {self._saldo:.2f} kr."
        )

    def vis_info(self):
        return (
    f"KontoEier: {self.kontoeier.vis_info()}\n"
    f"Kontonummer: {self.kontonummer}\n"
    f"Saldo: {self._saldo:.2f} kr."
                )
class Kontoeier:
    neste_kontoeier= 1
    def __init__ (self,navn:str, etternavn:str, telefonummer:int):
        self.navn=navn
        self.etternavn=etternavn
        self.telefonummer=telefonummer
        self.kontoer=()
        Bankkonto.neste_kontonummer += 1
    def vis_info(self):
        return (
    f"kontoeier: {self.kontoeier.vis_info()}\n"
    f"Kontonummer: {self.kontonummer}\n"
    f"Saldo: {self._saldo:.2f} kr."
                )

class BSUkonto[Bankkonto]:()
"""BSU konto har et annet innskudd per år system fordi man får høyere rente"""
def __init__ (self, maks_beløp:int, total_innskudd_i_år:float):
    #super().
    self.maks_beløp=maks_beløp
    self.total_innskudd_i_år=total_innskudd_i_år

class SpareKonto[Bankkonto]():
    """SpareKonto har limitert antall uttak og utakk i år"""
def __init__(self, maks_antall_uttak:int, antall_utakk_i_år:int):
    self.maks_antall_uttak=maks_antall_uttak
    self.antall_utakk_i_år=antall_utakk_i_år

#Kontoeier = Bankkonto("Ola", "1", "100")
#Bankkonto1 = Bankkonto(Kontoeier1)
#Bankkonto1.sett_inn(1000)
#Bankkonto1.ta_ut(250)
#print(Bankkonto1.vis_info())

kontoeier1=Kontoeier("Thomas","s","+47 1234")
bankkonto1=Bankkonto(kontoeier1)
print(kontoeier1.hent_saldo)

#print(kontoeier1.navn)
#print(kontoeier1.navn)
#assert kontoeier1.navn=="Thomas", "navnet er ikke satt"


kontoer = []
#Deloppgave2
while True:
    print("==============================")
    print("Bankens Bank")
    print("==============================")
    print("1. Lag et bankkonto")
    print("2. Sette inn penger")
    print("3. Vise kontoinformation")
    print("4. Vis kontoinformation")
    print("5. Vis alle kontoene")


    valg=input("Velg et alternativ: ")
    if valg=="1":
        Bankkonto=(str(input("Skriv inn Navn: ")))
    elif valg=="2":
        Bankkonto.sett_inn()
    elif valg=="3":
        Bankkonto.ta_ut
        print(Bankkonto.ta_ut)
    elif valg=="4":
        Bankkonto.vis_info
    elif valg=="5":
        Bankkonto.vis_info
    elif valg=="0":
        break
    else:
        print("error")


