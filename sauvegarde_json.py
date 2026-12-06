# Classe SauvegardeJSON : enregistre les victoires des joueurs dans un fichier JSON

import json
import os


class SauvegardeJSON:

    def __init__(self, fichier="joueurs.json"):
        self.fichier = fichier

    def charger(self):
        # Si le fichier n'existe pas encore, on retourne un dictionnaire vide
        if not os.path.exists(self.fichier):
            return {}
        with open(self.fichier, "r", encoding="utf-8") as f:
            return json.load(f)

    def sauvegarder(self, joueur):
        donnees = self.charger()
        donnees[joueur.nom] = joueur.victoires
        with open(self.fichier, "w", encoding="utf-8") as f:
            json.dump(donnees, f, indent=4, ensure_ascii=False)
