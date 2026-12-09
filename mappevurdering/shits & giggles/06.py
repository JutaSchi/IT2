#Lag en klasse Kjoretoy, og underklassene Bil og Motorsykkel. Bruk arv, super() og overskriv metoden vis_info().
class Kjoretoy:

    def __init__(self, merke, modell):
        self.merke = merke
        self.modell = modell

    def vis_info(self):
        print(f"{self.merke} {self.modell}")


class Bil(Kjoretoy):

    def __init__(self, merke, modell, antall_dorer):
        super().__init__(merke, modell)
        self.antall_dorer = antall_dorer

    def vis_info(self):
        print(
            f"Bil: {self.merke} {self.modell}, "
            f"{self.antall_dorer} dører"
        )


class Motorsykkel(Kjoretoy):

    def __init__(self, merke, modell, har_sidevogn):
        super().__init__(merke, modell)
        self.har_sidevogn = har_sidevogn

    def vis_info(self):
        print(
            f"Motorsykkel: {self.merke} {self.modell}, "
            f"Sidevogn: {self.har_sidevogn}"
        )


# Opprett objekter
bil = Bil("Toyota", "Corolla", 5)
motorsykkel = Motorsykkel("Yamaha", "MT-07", False)

# Legg objektene i en liste
kjoretoy_liste = [bil, motorsykkel]

# Polymorfisme
for kjoretoy in kjoretoy_liste:
    kjoretoy.vis_info()