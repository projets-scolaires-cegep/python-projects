def infoMatrice(mat):
    somme=0
    taille=0

    for i in mat:
        for j in i:
            somme += j
            taille += 1

    print(somme,taille)

m1 = [[1, 1], [2, 2], [3, 3], [4, 4]]
m2 = [[10, 10, 10], [20, 20, 20], [30, 30, 30]]

infoMatrice(m1)  # Affiche 20, 8
infoMatrice(m2)  # Affiche 180, 9