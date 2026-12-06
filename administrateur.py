# Classe Administrateur : une Personne qui peut voir et effacer les scores OSCAR JHOSSUA MORILLO

from personne import Personne


class Administrateur(Personne):

    def __init__(self, nom, mot_de_passe):
        super().__init__(nom)
        self.mot_de_passe = mot_de_passe

    def verifier(self, mot):
        return mot == self.mot_de_passe

    def voir_scores(self, sauvegarde):
        return sauvegarde.charger()

    def effacer_scores(self, sauvegarde):
        with open(sauvegarde.fichier, "w", encoding="utf-8") as f:
            f.write("{}")
