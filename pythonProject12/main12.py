def cent(a):
    if a == 0:
        return 0
    elif a < 0:
        return a-100
    else:
        return a+100

def taille(b):
    return len(b)

def carree(c):
    return c**2

def alphabet(d):
    az = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
    return az[d]


nb = [1, 2, 10, 23, 45, -34, 0, -90, 36, 16]
nb2 = [0, 25, 4]
chaine = ["bateau", "wagon", "autobus", "xylophone", "bicyclette"]

liste = list(map(cent, nb))
liste2 = list(map(taille, chaine))
liste3 = list(map(carree, nb))
liste4 = list(map(alphabet, nb2))
print(liste)
print(liste2)
print(liste3)
print(liste4)
