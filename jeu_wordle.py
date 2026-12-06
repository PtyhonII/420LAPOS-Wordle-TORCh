
"""
Partie de Timothy Nguyen : JeuWordle + grille Wordle (6 lignes x 5 colonnes)
avec affichage des indices/couleurs.

"""

import tkinter as tk

# Etats possibles d'une lettre
CORRECT = "correct"    # bonne lettre, bonne place   (vert)
PRESENT = "present"    # bonne lettre, mauvaise place (jaune)
ABSENT = "absent"      # lettre absente du mot        (gris)

COULEURS = {
    CORRECT: "#6aaa64",
    PRESENT: "#c9b458",
    ABSENT: "#787c7e",
    None: "#ffffff",
}


class JeuWordle:
    """Logique du jeu : 5 lettres, 6 tentatives maximum."""

    LONGUEUR = 5
    MAX_TENTATIVES = 6

    def __init__(self, mot_secret):
        mot_secret = mot_secret.strip().upper()
        if len(mot_secret) != self.LONGUEUR or not mot_secret.isalpha():
            raise ValueError(f"Le mot secret doit avoir {self.LONGUEUR} lettres.")
        self.mot_secret = mot_secret
        self.tentatives = []   # liste de mots proposes
        self.resultats = []    # liste de listes d'etats (un par lettre)

    # ----- evaluation ---------------------------------------------------
    def evaluer(self, proposition):
        """Retourne la liste des etats (CORRECT / PRESENT / ABSENT).

        Gere correctement les lettres en double : une lettre du mot secret
        ne peut etre « consommee » qu'une seule fois.
        """
        proposition = proposition.upper()
        etats = [ABSENT] * self.LONGUEUR
        restantes = {}

        # 1re passe : lettres bien placees
        for i, (p, s) in enumerate(zip(proposition, self.mot_secret)):
            if p == s:
                etats[i] = CORRECT
            else:
                restantes[s] = restantes.get(s, 0) + 1

        # 2e passe : lettres presentes mais mal placees
        for i, p in enumerate(proposition):
            if etats[i] == ABSENT and restantes.get(p, 0) > 0:
                etats[i] = PRESENT
                restantes[p] -= 1

        return etats

    # ----- deroulement --------------------------------------------------
    def soumettre(self, proposition):
        """Enregistre une tentative et retourne ses etats.

        Leve ValueError si la proposition est invalide ou si la partie
        est deja terminee.
        """
        proposition = proposition.strip().upper()
        if self.est_terminee():
            raise ValueError("La partie est terminee.")
        if len(proposition) != self.LONGUEUR or not proposition.isalpha():
            raise ValueError(f"Entre un mot de {self.LONGUEUR} lettres.")

        etats = self.evaluer(proposition)
        self.tentatives.append(proposition)
        self.resultats.append(etats)
        return etats

    def est_gagne(self):
        return bool(self.tentatives) and self.tentatives[-1] == self.mot_secret

    def est_perdu(self):
        return not self.est_gagne() and len(self.tentatives) >= self.MAX_TENTATIVES

    def est_terminee(self):
        return self.est_gagne() or self.est_perdu()

    def tentatives_restantes(self):
        return self.MAX_TENTATIVES - len(self.tentatives)

    def reinitialiser(self, nouveau_mot):
        """Pour le bouton « Rejouer »."""
        self.__init__(nouveau_mot)

    def vers_dict(self):
        """Pratique pour SauvegardeJSON (Jhosua)."""
        return {
            "mot_secret": self.mot_secret,
            "tentatives": self.tentatives,
            "gagne": self.est_gagne(),
        }


class GrilleWordle(tk.Frame):
    """Grille graphique 6 lignes x 5 colonnes avec couleurs d'indices."""

    def __init__(self, parent, lignes=JeuWordle.MAX_TENTATIVES,
                 colonnes=JeuWordle.LONGUEUR):
        super().__init__(parent)
        self.lignes = lignes
        self.colonnes = colonnes
        self.cases = []
        for r in range(lignes):
            rangee = []
            for c in range(colonnes):
                lbl = tk.Label(
                    self, text="", width=3, height=1,
                    font=("Helvetica", 24, "bold"),
                    bg=COULEURS[None], fg="black",
                    relief="solid", borderwidth=2,
                )
                lbl.grid(row=r, column=c, padx=3, pady=3)
                rangee.append(lbl)
            self.cases.append(rangee)

    def afficher_tentative(self, ligne, mot, etats):
        """Ecrit le mot dans la ligne et colore chaque case."""
        for c, (lettre, etat) in enumerate(zip(mot.upper(), etats)):
            case = self.cases[ligne][c]
            case.config(text=lettre, bg=COULEURS[etat],
                        fg="white" if etat else "black")

    def vider(self):
        for rangee in self.cases:
            for case in rangee:
                case.config(text="", bg=COULEURS[None], fg="black")


# ----- Petite demo pour tester ma partie seule -------------------------
if __name__ == "__main__":
    jeu = JeuWordle("PIANO")

    racine = tk.Tk()
    racine.title("Wordle - test grille")
    grille = GrilleWordle(racine)
    grille.pack(padx=20, pady=20)

    message = tk.Label(racine, text="", font=("Helvetica", 12))
    entree = tk.Entry(racine, font=("Helvetica", 16), width=8)

    def valider(_=None):
        try:
            etats = jeu.soumettre(entree.get())
        except ValueError as e:
            message.config(text=str(e))
            return
        grille.afficher_tentative(len(jeu.tentatives) - 1, jeu.tentatives[-1], etats)
        entree.delete(0, tk.END)
        if jeu.est_gagne():
            message.config(text="Bravo, tu as gagne !")
        elif jeu.est_perdu():
            message.config(text=f"Perdu ! Le mot etait {jeu.mot_secret}.")
        else:
            message.config(text=f"Tentatives restantes : {jeu.tentatives_restantes()}")

    entree.pack()
    entree.bind("<Return>", valider)
    tk.Button(racine, text="Valider", command=valider).pack(pady=5)
    message.pack(pady=5)
    racine.mainloop()
