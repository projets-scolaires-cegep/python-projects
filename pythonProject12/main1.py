print("Entrez le nombre d'élèves")
nbEleves=int(input())
somme=0

for k in range(1,nbEleves+1):
    note = int(input(f"Entrez la note de l'élève no.{k} : "))
    if (note < int(60)):
        print("L'élève no.",k,"a un échec")
    somme=somme+note
moyenne=(somme/nbEleves)
print("La moyenne de la classe est",moyenne)




