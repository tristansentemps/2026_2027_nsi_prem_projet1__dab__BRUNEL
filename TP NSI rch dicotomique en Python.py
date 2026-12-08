L = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 35]
i = 31
x = i
def recherche_sequentielle(L, x):
    if x in L:
        indice = L.index(x)
        print(f"Le nombre {x} existe et se trouve à l'indice {indice+1}")
    else:
        print("-1")
recherche_sequentielle(L, x)