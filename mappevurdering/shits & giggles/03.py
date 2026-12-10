#Skriv ut karakterene, lag en gjennomsnittsfunksjon,
#finn eleven med høyest gjennomsnitt og lag en funksjon for å legge til karakterer.
elever = {
    "Emma": [5, 4, 6],
    "Jonas": [3, 4, 4],
    "Sara": [6, 5, 5],
    "Noah": [2, 3, 4]
}

# a) Skriv ut elever og karakterer
for navn, karakterer in elever.items():
    print(navn, karakterer)
    
# b) Beregn gjennomsnitt
def beregn_gjennomsnitt(karakterer):
    return sum(karakterer) / len(karakterer)


# c) Skriv ut gjennomsnitt for alle
for navn, karakterer in elever.items():
    snitt = beregn_gjennomsnitt(karakterer)
    print(navn, round(snitt, 2))


# d) Finn eleven med høyest gjennomsnitt
beste_elev = max(
    elever,
    key=lambda navn: beregn_gjennomsnitt(elever[navn])
)

print("Beste elev:", beste_elev)
print("Gjennomsnitt:", beregn_gjennomsnitt(elever[beste_elev]))


# e) Legg til ny karakter
def legg_til_karakter(navn, karakter):
    if navn in elever and 1 <= karakter <= 6:
        elever[navn].append(karakter)
    else:
        print("Ugyldig elev eller karakter.")


legg_til_karakter("Emma", 5)
print(elever["Emma"])