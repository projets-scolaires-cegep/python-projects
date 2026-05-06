from random import *

n=randint(0,100)
print(n)

if (n%2) == 0 and (n%5) == 0:
    print("Le nombre est divisible par 2 ET 5")
elif (n%2) == 0:
    print("Le nombre est divisible par 2")
elif (n%5) == 0:
    print("Le nombre est divisible par 5")

