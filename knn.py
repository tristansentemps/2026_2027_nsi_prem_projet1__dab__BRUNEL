


EXERCICE 5:

from math import sqrt

def euclidienne(a, b):
    return sqrt((a[0] - b[0])**2 + (a[1] - b[1])**2)

def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def tchebychev(a, b):
    return max(abs(a[0] - b[0]), abs(a[1] - b[1]))


# Pour A(1,1) et B(4,5), on obtient :
# Tchebychev = 4, Euclidienne = 5, Manhattan = 7.
# Cet ordre n'est pas toujours valable.
# Si les points sont alignés horizontalement ou verticalement,
# les trois distances sont égales.

EXERCICE 7:

DISTANCES = {
    "euclidienne": euclidienne,
    "manhattan": manhattan,
    "tchebychev": tchebychev
}




for nom, fonction in DISTANCES.items():
    print(nom, fonction(a, b))



EXERCICE 8:

    import json

def charger(nom_fichier):
    with open(nom_fichier, "r", encoding="utf-8") as fichier:
        donnees = json.load(fichier)

    fleurs = []

    for fleur in donnees:
        longueur = fleur["longueur"]
        largeur = fleur["largeur"]
        espece = fleur["espece"]

        fleurs.append((longueur, largeur, espece))

    return fleurs