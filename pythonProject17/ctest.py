from c import Forme, Cercle, Carre

c = Cercle(0, 0, 5)
print("Cercle :")
print("Périmètre :", c.perimetre(c.taille))
print("Aire :", c.aire(c.taille))
print()

carre = Carre(2, 3, 4)
print("Carré :")
print("Périmètre :", carre.perimetre())
print("Aire :", carre.aire(carre.taille))
print()

forme = Forme(0, 0, 10, 6)
print("Forme générique :")
print("Périmètre :", forme.perimetre())
try:
    forme.aire()
except NotImplementedError as e:
    print("Erreur attendue:", e)