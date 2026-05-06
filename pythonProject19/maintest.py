from main import *

print("Ce programme affiche tous les nombres premiers entre deux nombres (inclusivement).")
n1 = int(input("Entrez la limite inférieure: "))
n2 = int(input("Entrez la limite supérieure: "))

liste = trouverNombresPremiers(n1, n2)

print(f"Nombres premiers entre {n1} et {n2} : {liste}")
