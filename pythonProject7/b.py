def compteur_de_lettres(a,b):
    global compteur
    compteur=0
    l=len(a)
    for i in range(0,l):
        if a[i] == b:
            compteur=compteur+1
    return compteur


a=input("Saisir la chaine de charactère:")
b=input("Saisir le charactère à compter:")
nb = compteur_de_lettres(a, b)
print(nb)