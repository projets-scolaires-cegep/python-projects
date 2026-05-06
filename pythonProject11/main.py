M = [[128,192,128,192,128],
     [224,0,228,0,224],
     [228,228,228,228,228],
     [224,64,64,64,224],
     [192,192,192,192,192]]
n = len(M)
p = len(M[0])
N = [[0 for j in range(p)] for i in range(n)]

for i in range(n):
    for j in range(p):
        voisins = [
            M[(i - 1) % n][(j - 1) % p],
            M[(i - 1) % n][j],
            M[(i - 1) % n][(j + 1) % p],
            M[i][(j - 1) % p],
            M[i][j],
            M[i][(j + 1) % p],
            M[(i + 1) % n][(j - 1) % p],
            M[(i + 1) % n][j],
            M[(i + 1) % n][(j + 1) % p]
        ]

        voisins.sort()
        N[i][j] = voisins[4] 

for e in N:
    print(e)