#Lag et nettbutikksystem med produkter og priser. Lag funksjoner for utskrift, prissøk, totalpris og det dyreste produktet.

produkter = {
    "Laptop": 8999,
    "Mus": 299,
    "Tastatur": 799,
    "Skjerm": 2499
}


# a) Skriv ut produkter
def vis_produkter():
    for navn, pris in produkter.items():
        print(f"{navn}: {pris} kr")


# b) Finn pris
def finn_pris(produkt):
    return produkter.get(produkt)


# c og d) Beregn totalpris
def beregn_totalpris(handleliste):
    total = 0

    for produkt in handleliste:
        pris = finn_pris(produkt)

        if pris is not None:
            total += pris

    return total


# e) Finn dyreste produkt
def dyreste_produkt():
    return max(produkter, key=produkter.get)


handleliste = ["Laptop", "Mus", "Mus", "Skjerm"]

vis_produkter()

print("Pris på mus:", finn_pris("Mus"))
print("Totalpris:", beregn_totalpris(handleliste))
print("Dyreste produkt:", dyreste_produkt())