solde=1200
semaines=0
while solde<1500:
    solde=int(0.95*solde)+100
    semaines=semaines+1
    print("Dans",semaines,"semaines", "le solde sera=$",solde)