# Partie I
# Q1
UneMatrice = [[0, 1], [2, 3]]

def AfficheContenu(UneMatrice):
    for ligne in UneMatrice:
        print(ligne)

AfficheContenu(UneMatrice)

# Q2
def Recherche(element, Matrice):
    for ligne in Matrice:
        if element in ligne:
            return True
    return False

print(Recherche(5, UneMatrice))  
print(Recherche(2, UneMatrice))  

# Q3
def Occurrence(element, Matrice):
    somme = 0
    for ligne in Matrice:
        somme += ligne.count(element)
    return somme

print(Occurrence(2, UneMatrice))  
print(Occurrence(5, UneMatrice))  