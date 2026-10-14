import json
from tabulate import tabulate

# Data: Lagre relevant JSON data i passende strukturer
def read_data(file):
    """ Leser data fra json filen into appropiated datastruturer """
    
    with open(file, encoding="utf-8") as f:
        data = json.load(f)
    
    fagområder = set()
    for fag in data:
        
        if not fag["Fagomraadenavn"] in fagområder:
            fagområder.add(fag["Fagomraadenavn"].lower())
        
        
    return fagområder, data  #liste med fag

#Logikk: funksjoner for å hente fyltrerte data

"""
  {
    "Fagkategorinavn":"Estetiske fag",
    "Fagomraadenavn":"Dansefag",
    "Opplaeringsfagnavn":"Dans i perspektiv 2",
    "2022-23":"311",
    "2023-24":"296",
    "2024-25":"300"
  }
"""
def hent_fag_per_fagområde(fag, bruker_fagområde):
    resultat = {}
    for f in fag:
        fagområde = f["Fagomraadenavn"]
        if fagområde.lower() == bruker_fagområde:        
            if not fagområde in resultat:
                resultat[f["Fagomraadenavn"]] = [f["Opplaeringsfagnavn"]]
            else:
                resultat[f["Fagomraadenavn"]].append(f["Opplaeringsfagnavn"])
            
    return resultat       
        
    

import numpy
def hent_elever_per_fagområde(fag):    
    resultat = {}
    for f in fag:
        fagområde = f["Fagomraadenavn"]
        antall_elever = numpy.array([int(f["2022-23"]), int(f["2023-24"]), int(f["2024-25"])])
      
        if fagområde not in resultat.keys():
            resultat[fagområde] = antall_elever
        else:
            resultat[fagområde] += antall_elever

    tabel_data = []
    for fagområde, antall_elever in resultat.items():
        tabel_data.append([fagområde, *antall_elever])
   
    return tabel_data


#Brukergrensesnitt for å håndtere bruker interaksjon
def vis_meny():
    """Skriver ut menyalternativene til skjermen."""
    print("=== HOVEDMENY ===")
    print("1. Vis elever per fagområde ")
    print("2. Vis fag per fagområde")
    print("3. Avslutt")

def vis_data(tabell_data, overskrifter = []):
     print(tabulate(tabell_data, headers=overskrifter))

def main():
    fagområder, fag = read_data("fag.json")
    while True:
        vis_meny()
        
        valg = input("\nVelg et alternativ (1-3): ").strip()
        if valg == "1":
            vis_data(hent_elever_per_fagområde(fag), ["Fagområde", "2022-23", "2023-24", "2024-25"])
            
        elif valg == "2":
            for fagområde in fagområder:
                print(fagområde)
            fagområde = input("Velg en fagområde: ").lower()
            print("\n")
            vis_data(hent_fag_per_fagområde(fag, fagområde), ["Fag"])
         
        elif valg == "3":
            print("\nAvslutter programmet.")
            break  # Bryter ut av while-løkken
        else:
            print("\n[!] Ugyldig valg. Vennligst oppgi et tall fra menyen.\n")


if __name__ == "__main__":
    main()