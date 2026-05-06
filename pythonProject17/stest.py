from s import *

compte_courant = Compte()
compte_epargne1 = CompteEpargne()
compte_epargne2 = CompteOperation()

compte_courant.deposer(1000)
compte_epargne1.deposer(2000)
compte_epargne2.deposer(1500)

print("Soldes initiaux :")
print("Compte courant :", compte_courant._solde)
print("Compte épargne 1 :", compte_epargne1._solde)
print("Compte opération :", compte_epargne2._solde)

compte_courant.retirer(200)
compte_epargne2.faireCheque(500)

print("\nAprès retraits/chéques :")
print("Compte courant :", compte_courant._solde)
print("Compte épargne 1 :", compte_epargne1._solde)
print("Compte opération :", compte_epargne2._solde)

compte_courant.verserInteret()
compte_epargne1.verserInteret()
compte_epargne2.verserInteret()

print("\nAprès versement des intérêts :")
print("Compte courant :", compte_courant._solde)
print("Compte épargne 1 :", compte_epargne1._solde)
print("Compte opération :", compte_epargne2._solde)