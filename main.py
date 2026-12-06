# Ce fichier crée la fenetre, affiche la page d'accueil et lance la grille Hammouma Chiraz #
import tkinter as tk
from ecran_accueil import page_accueil
from jeu_wordle import GrilleWordle

def jouer(joueur):
    for element in fenetre.winfo_children():
        element.destroy()
    tk.Label(fenetre, text="Joueur : " + joueur.nom).pack()
    GrilleWordle(fenetre).pack()


fenetre =  tk.Tk()
page_accueil(fenetre, jouer)
fenetre.mainloop()