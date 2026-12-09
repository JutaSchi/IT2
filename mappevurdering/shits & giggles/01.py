#Lag et program som spør etter navn, alder og favorittfag.
# Beregn alder om fem år. Spør også om gjennomsnittskarakter,
# og håndter ugyldig tallinput.

navn = input("Hva heter du? ")
alder = int(input("Hvor gammel er du? "))
favorittfag = input("Hva er favorittfaget ditt? ")

print(f"{navn} er {alder} år og liker {favorittfag}.")

alder_fem_aar = alder + 5
print(f"Om fem år er du {alder_fem_aar} år.")

try:
    gjennomsnitt = float(input("Hva er gjennomsnittskarakteren din? "))
    print(f"Gjennomsnittet ditt er {gjennomsnitt:.1f}")
except ValueError:
    print("Feil! Du må skrive inn et tall.")