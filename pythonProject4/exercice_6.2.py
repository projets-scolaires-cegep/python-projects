import random
essais=0
deviner=random.randint(0,10)

while essais<3:
    guess=int(input("Devinez un nombre en 0 et 10: "))
    essais+=1
    if guess==deviner:
        break
if essais==3:
    print("C’était malheureusement votre dernière tentative et vous avez échoué.")
    print("Le nombre à deviner était",deviner)
else:
    print("Très bien, vous avez deviné le nombre",deviner,"au bout de",essais,"tentatives ")