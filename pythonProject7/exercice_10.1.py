a = [32, 5, 12, 8, 3, 75, 2, 15]
print("Liste avant condition :", a)
b = []
m = 0

for i in a:
    if a[m] > 10: 
        b.append(a[m])
    m += 1 

print("Liste apres condition :", b)
print("----------")



l = [14,50,100,125,500]
print("Liste avant ajout du nombre :", l)
entier = int(input("Entrez un entier: "))
a=-1

for i in range((len(l))):
    a=a+1
    if entier < l[a]:
        l.insert(i,entier)
        break

print(l)


