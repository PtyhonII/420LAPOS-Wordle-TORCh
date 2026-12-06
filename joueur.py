# Chiraz Hammouma #

from personne import Personne 

class Joueur(Personne):

    def __init__(self, nom):
        super().__init__(nom)
        self.victoires = 0