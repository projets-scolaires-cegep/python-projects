import math


cote=int(input("Saisir la valeur du coté du triangle équilatéral: "))
perimetre=float(cote*3)
aire = (math.sqrt(3)/4) * cote**2
print(perimetre)
print(aire)
reponse=f"Le triangle de coté= {cote} a un périmètre de {perimetre} et une aire de {aire}"
print(reponse)