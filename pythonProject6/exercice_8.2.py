def surfCercle(R):
    from math import pi
    aire=pi*(R**2)
    return aire
R=float(input("Entrez la mesure du rayon "))
print("L'aire est ", surfCercle(R))
