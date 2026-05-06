l1 = [1,2,3,4]
l2 = [11,12,13,14]
l3 = [21,22,23,24]
mat1 = [l1,l2,l3]

print("Matrice:")
for i in mat1:
    print(i)

a=0
for i in range(len(mat1)):
    for j in range(len(l1)):
        a += mat1[i][j]

print("La somme des éléments de la matrice est",a)