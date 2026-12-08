
from math import sqrt
import json

def euclidienne(a, b):
    return sqrt((a[0] - b[0])**2 + (a[1] - b[1])**2)

def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def tchebychev(a, b):
    return max(abs(a[0] - b[0]), abs(a[1] - b[1]))



DISTANCES = {
    "euclidienne": euclidienne,
    "manhattan": manhattan,
    "tchebychev": tchebychev
}

def charger(nom_fichier):
    with open(nom_fichier, "r", encoding="utf-8") as fichier:
        donnees = json.load(fichier)

    fleurs = []

    for fleur in donnees:
        fleurs.append((
            fleur["longueur"],
            fleur["largeur"],
            fleur["espece"]
        ))

    return fleurs 


def 