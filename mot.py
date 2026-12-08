#Rima Bakir gr:0001 -- Classe mot
import tkinter as tk
import random
from tkinter import messagebox            # importation du module messagebox de tkinter pour afficher des boîtes de dialogue
import os                                 # importation du module os pour la manipulation des chemins de fichiers
import unicodedata                        # importation du module unicodedata pour la manipulation des caractères Unicode

def sans_accents(texte):
    return "".join(c for c in unicodedata.normalize("NFD", texte)  # décompose les caractères accentués en caractères de base et marques diacritiques
                   if unicodedata.category(c) != "Mn")            # filtre les caractères de catégorie "Mn" (marques diacritiques) pour ne conserver que les caractères de base

def charger_mots(nom_fichier="mots.txt"):                            # fonction pour charger les mots depuis un fichier texte
    chemin = os.path.join(os.path.dirname(__file__), nom_fichier)   # construit le chemin complet vers le fichier mots.txt en utilisant le répertoire du script actuel
    mots = []                                                        # liste vide pour stocker les mots valides
    try:
        with open(chemin, encoding="utf-8") as f:                 # ouvre le fichier mots.txt en mode lecture avec l'encodage UTF-8
            for ligne in f:
                mot =sans_accents(ligne.strip().upper())          # enlève les accents et transforme les lettres en majuscules: "École" -> "ECOLE" pour chaque mot
                if len(mot) == 5 and mot.isalpha():                # vérifie si le mot est composé de 5 lettres et ne contient que des lettres alphabétiques
                    mots.append(mot)
    except FileNotFoundError:
        mots = ["PIANO", "TABLE", "LIVRE", "FLEUR", "POMME"]       # liste de secours dans except au cas ou le fichier est supprimé ne s'ouvre pas
    return mots

MOTS = charger_mots()


class Mot(tk.Frame): #définition de la classe Mot qui hérite de tk.Frame
    def __init__(self, parent, action_valider): #definition du constructeur,le parent (la fenêtre principale) et une fonction action_valider 
        super().__init__(parent) 
        self.action_valider = action_valider
 
        tk.Label(self, text="mot").pack(side=tk.LEFT)             #Methode pack() pour placer le label "mot" à gauche du frame
        self.saisie = tk.Entry(self, width=8, font=("Arial", 16)) #definition de la zone de saisie pour entrer le mot, avec une largeur de 8 caractères et une police Arial de taille 16
        self.saisie.pack(side=tk.LEFT, padx=5)                       #Zone de saisie du mot à gauche du frame, avec un espace horizontal de 5 pixels
        self.bouton = tk.Button(self, text="Valider", command=self.valider) # Création d'un bouton "Valider" , qui appelle la méthode valider() lorsqu'il est cliqué
        self.bouton.pack(side=tk.LEFT)                             #Placement du bouton "Valider" à gauche du frame
    def valider(self):                                             #Definition de la méthode valider() 
        mot = sans_accents(self.saisie.get().upper().strip())      #Récupère le mot saisi par l'utilisateur, le convertit en majuscules et supprime les espaces avant et après
        if len(mot) == 5 and mot.isalpha():                        #Vérifie si le mot saisi est composé de 5 lettres et ne contient que des lettres alphabétiques
            try:                                                   #ouvre un bloc try pour gérer les exceptions potentielles lors de l'appel de la fonction action_valider()
                fini = self.action_valider(mot)                    #Appelle la fonction action_valider() avec le mot saisi en argument, et stocke le résultat dans la variable fini
                self.saisie.delete(0, tk.END)                      #Efface le contenu de la zone de saisie après la validation du mot
                if fini:
                    self.bouton.config(state=tk.DISABLED)          #Désactive le bouton "Valider" si la fonction action_valider() retourne True, ce qui signifie que le jeu est terminé
            except Exception as e:
                messagebox.showerror("Erreur", f"Une erreur est survenue : {e}") #affiche un message d'erreur si une exception est levée lors de l'appel de la fonction action_valider()
        else:
            messagebox.showerror("Erreur", "Veuillez entrer un mot de 5 lettres.") #Affiche un message d'erreur si le mot saisi n'est pas valide (pas 5 lettres ou contient des caractères non alphabétiques)
    
    @staticmethod                                                  #Définition d'une méthode statique qui ne dépend pas de l'instance de la classe
    def choisir():                                                 #Definition de la méthode choisir()
        return random.choice(MOTS)                                 #Retourne un mot de 5 lettres choisi au hasard dans la liste MOTS
