from random import *
l = []
nb = int(input("Saisir le nombre de nombre(s) à générer: "))

for i in range(nb):
    l.append(randint(1,500))
print("Voici la liste:",l)

l2=[]
for i in range(len(l)):
    if (l.count(l[i])) != 1:
        if l[i] not in l2:
            l2.append(l[i])

if len(l2) == 0:
    print("Il n'y a pas de double")
else:
    print("Il y a au moins un double pour la ou les valeur(s)",l2)





