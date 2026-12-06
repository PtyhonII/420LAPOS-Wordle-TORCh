# Écran d'accueil Wordle # 
# J'utilise Tkinter afin de simplifier le début du code et il n"y a rien à installer. il fonctionne aussi sur plusieurs OS. #
# Chiraz Hammouma #

import tkinter as tk
from tkinter import messagebox
from joueur import Joueur

def page_accueil(fenetre, jouer):

    titre = tk.Label(fenetre, text="Wordle", font=("Brush Script Mt", 36))
    titre.pack()

    regles = tk.Label(fenetre, text="Trouvez le mot!")
    regles.pack()

    texte_nom = tk.Label(fenetre, text="Votre nom :")
    texte_nom.pack()

    champ_nom = tk.Entry(fenetre)
    champ_nom.pack()

    def commencer():
        nom= champ_nom.get()
        if nom !="":
            jouer(Joueur(nom))

    bouton = tk.Button(fenetre, text="Commencer", command=commencer)
    bouton.pack()


if __name__ == "__main__":
    fenetre= tk.Tk()
    page_accueil (fenetre, print)
    fenetre.mainloop()

