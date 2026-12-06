# Écran de fin : victoire ou défaite + bouton « Rejouer » + sauvegarde OSCAR JHOSSUA MORILLO

import tkinter as tk
from sauvegarde_json import SauvegardeJSON


def page_fin(fenetre, gagne, mot_secret, joueur, rejouer):
    # On efface l'écran précédent (la grille)
    for element in fenetre.winfo_children():
        element.destroy()

    if gagne:
        joueur.victoires = joueur.victoires + 1
        message = "Bravo " + joueur.nom + ", tu as gagné !"
    else:
        message = "Perdu ! Le mot était " + mot_secret

    # Sauvegarde des victoires dans le fichier JSON
    SauvegardeJSON().sauvegarder(joueur)

    texte = tk.Label(fenetre, text=message, font=("Helvetica", 18))
    texte.pack(pady=20)

    score = tk.Label(fenetre, text="Victoires : " + str(joueur.victoires),
                     font=("Helvetica", 14))
    score.pack()

    bouton = tk.Button(fenetre, text="Rejouer", font=("Helvetica", 14),
                       command=rejouer)
    bouton.pack(pady=20)


# Pour tester l'écran tout seul
if __name__ == "__main__":
    from joueur import Joueur

    fenetre = tk.Tk()
    fenetre.geometry("400x300")
    page_fin(fenetre, True, "PIANO", Joueur("Chiraz"), fenetre.destroy)
    fenetre.mainloop()
