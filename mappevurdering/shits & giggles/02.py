#Registrer temperaturer for sju dager.
#Beregn gjennomsnitt, høyeste og laveste temperatur.
#Skriv ut temperaturer over gjennomsnittet. Håndter ugyldig input.
temperaturer = []

for dag in range(7):
    while True:
        try:
            temp = float(input(f"Temperatur dag {dag + 1}: "))
            temperaturer.append(temp)
            break
        except ValueError:
            print("Ugyldig input. Skriv inn et tall.")

gjennomsnitt = sum(temperaturer) / len(temperaturer)
hoyest = max(temperaturer)
lavest = min(temperaturer)

print("Gjennomsnitt:", gjennomsnitt)
print("Høyeste temperatur:", hoyest)
print("Laveste temperatur:", lavest)

print("Temperaturer over gjennomsnittet:")

for temp in temperaturer:
    if temp > gjennomsnitt:
        print(temp)