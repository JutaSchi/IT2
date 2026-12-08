def tallspill(tall):
    forrige = None

    while tall != forrige:
        forrige = tall

        sifre = str(tall).zfill(4)

        stigende = int("".join(sorted(sifre)))
        synkende = int("".join(sorted(sifre, reverse=True)))

        nytt = synkende - stigende

        print(f"{tall} -> {synkende} - {stigende:04d} = {nytt}")

        tall = nytt

    return tall


tall = int(input("Skriv inn et firesifret tall: "))
tallspill(tall)