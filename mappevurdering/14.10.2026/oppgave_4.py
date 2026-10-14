
tall = [3, 1, 2, 6, 8, 2, 7, 7, 6, 8, 2, 7, 5, 8, 6, 3, 5, 4, 1, 6]

ord = ["xax", "er", "foff", "and", "em", "nu", "nei", "nuet",
       "nan", "momom", "sopp", "ost", "yax"]

# 1. Tell antall 7-ere
antall = 0
for n in tall:
    if n == 7:
        antall += 1
print("Antall 7-ere:", antall)

# 2. Tell tall mellom 2 og 5, inkludert
antall = 0
for n in tall:
    if n >= 2 and n <= 5:
        antall += 1
print("Antall tall mellom 2 og 5:", antall)

# 3. Tell ord med minst 3 tegn
antall = 0
for tekst in ord:
    if len(tekst) >= 3:
        antall += 1
print("Antall ord med minst 3 tegn:", antall)

# 4. Tell ord med minst 3 tegn og lik første og siste bokstav
antall = 0
for tekst in ord:
    if len(tekst) >= 3 and tekst[0] == tekst[-1]:
        antall += 1
print("Antall ord som oppfyller begge krav:", antall)
