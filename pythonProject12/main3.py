l = [20,30,40,50,60]
#
a=0
while a != 5:
    print(l[a])
    a=a+1
#
for i in range(0,5):
    print(l[i])
#
produit=1
for i in range(0,5):
    produit=produit*int(l[i])
print("Le produit est",produit)