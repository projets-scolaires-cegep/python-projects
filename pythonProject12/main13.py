pos = lambda a: a >= 0
pp = lambda b: (b % 2) == 0 and b >= 0
dd = lambda c: (c % 10) != 0
la = lambda d: d[0] == "a" or d[0] == "A"

taille = lambda e: len(e)
carre = lambda f: f**2

nom_famille = lambda g: g.split(" ")[-1]

nb = [1, 2, 10, 23, 45, -34, 0, -90, 36, 16]
chaine = ["bateau", "wagon", "autobus", "xylophone", "bicyclette"]
l = ['Jon Postel', 'Linus Torvalds', 'Vint Cerf', 'Radia Perlman']

liste_pos = list(filter(pos, nb))
liste_pp = list(filter(pp, nb))
liste_dd = list(filter(dd, nb))
liste_la = list(filter(la, chaine))

liste_taille = list(map(taille, chaine))
liste_carre = list(map(carre, nb))

liste_triee = list(sorted(l, key=nom_famille))

print("Nombres positifs:", liste_pos)
print("Nombres pairs et positifs:", liste_pp)
print("Nombres non multiples de 10:", liste_dd)
print("Mots commençant par 'a':", liste_la)
print("Longueurs des mots:", liste_taille)
print("Carrés des nombres:", liste_carre)
print("Liste triée par nom de famille:", liste_triee)