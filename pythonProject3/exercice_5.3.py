nb1=int(input("Entrez un nombre:"))
op=input("Entez un opérateur:")
nb2=int(input("Entrez un nombre:"))
rep=int(input("Entrez la réponse:"))
nb_essais=1
while nb_essais<8:
    if op=="+":
        if nb1+nb2==rep:
            print("bravo")
            break
    elif op=="-":
        if nb1-nb2==rep:
            print("bravo")
            break
    elif op=="*":
        if nb1*nb2==rep:
            print("bravo")
            break
    elif op=="/":
        if nb1/nb2==rep:
            print("bravo")
            break
    nb_essais=nb_essais+1
    print("recommencez")
    rep=int(input("Entrez une autre réponse: "))
if nb_essais==8:
    print("Réessayez plus tard")
