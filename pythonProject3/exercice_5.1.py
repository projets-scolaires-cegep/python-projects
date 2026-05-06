nb_mois=5
nb_moutons=int(input("Entrez le nombre de moutons de départ:"))
for i in range(1,nb_mois+1):
    nb_moutons=int(nb_moutons*0.9)
print("Le nombre de moutons après",nb_mois,"mois est:", nb_moutons)