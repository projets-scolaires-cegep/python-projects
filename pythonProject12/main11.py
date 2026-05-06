def positif(a):
    return a >= 0

def pairpositif(b):
    return b >= 0 and b % 2 == 0

def divdix(c):
    return c % 10 != 0

def lettre_a(d):
    return d[0].lower() == "a"

def min_x(e):
    return "x" not in e.lower()


nb = [1, 2, 10, 23, 45, -34, 0, -90, 36, 16]
chaine = ["bateau", "wagon", "autobus", "xylophone", "bicyclette"]

liste1 = list(filter(positif, nb))
liste2 = list(filter(pairpositif, nb))
liste3 = list(filter(divdix, nb))
liste4 = list(filter(lettre_a, chaine))
liste5 = list(filter(min_x, chaine))

print("Positifs :", liste1)
print("Pairs positifs :", liste2)
print("Non multiples de 10 :", liste3)
print("Commence par a :", liste4)
print("Pas de x :", liste5)