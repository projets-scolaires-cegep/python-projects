from main2 import Cercle, Personne

liste = []
print("Quatres personnes a definir")
for i in range(4):
    p = Personne() 
    p.nom = input("Nom: ")
    p.age = int(input("Age: "))
    liste.append(p)

for pers in liste:
    print(pers.nom)

c = Cercle(7.5)
c1 = Cercle(0)

print(c.calcul_perimetre())

c1.set_rayon(2)
print(c1.calcul_perimetre())

c1.get_rayon()  

c1.x = 3
c1.x  