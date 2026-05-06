'''
Travail pratique 1
@author Cédric Charles
@matricule e2183337
@version 1.0 15-10-2021
'''
#texte et input
jour=int(input("Entrez le jour:\nExemple:\n\tPour le trentième jour du mois, entrez la valeur \"30\"\nN.B. Le programme ne vérifie pas la valiité de la date:"))
mois=int(input("Entrez le mois en chiffre:\n\tPour le mois de décembre, entrez la valeur \"12\"\nN.B. Le programme ne vérifie pas la validité de la date: "))
annee=int(input("Entrez l'année:\nExemple:\n\tPour l'année courante, entrez la valeur \"2019\"\nN.B. Le programme ne vérifie pas la validité de la date: "))

print("")
if mois==1:
    print("La date que vous avez entrée correspond à : ", jour,"Janvier",annee)
    print("")
    if jour==31:
        print("La date du lendemain est : ","1","Février",annee)
    else:
        print("La date du lendemain est : ", jour+1,"Janvier",annee)
#fév (spécial)
if mois==2:
    print("La date que vous avez entrée correspond à : ", jour,"Février",annee)
    print("")
    if ((annee%4==0) and (annee%100!=0)) or (annee%400==0):
        if jour==29:
            print("La date du lendemain est : ", 1, "Mars", annee)
        else:
            print("La date du lendemain est : ", jour + 1, "Février", annee)
    else:
        if jour==28:
            print("La date du lendemain est : ", 1, "Mars", annee)

if mois==3:
    print("La date que vous avez entrée correspond à : ", jour,"Mars",annee)
    print("")
    if jour==31:
        print("La date du lendemain est : ","1","Avril",annee)
    else:
        print("La date du lendemain est : ", jour+1,"Mars",annee)

if mois==4:
    print("La date que vous avez entrée correspond à : ", jour,"Avril",annee)
    print("")
    if jour==30:
        print("La date du lendemain est : ","1","Mai",annee)
    else:
        print("La date du lendemain est : ", jour+1,"Avril",annee)

if mois==5:
    print("La date que vous avez entrée correspond à : ", jour,"Mai",annee)
    print("")
    if jour==31:
        print("La date du lendemain est : ","1","Juin",annee)
    else:
        print("La date du lendemain est : ", jour+1,"Mai",annee)

if mois==6:
    print("La date que vous avez entrée correspond à : ", jour,"Juin",annee)
    print("")
    if jour==30:
        print("La date du lendemain est : ","1","Juillet",annee)
    else:
        print("La date du lendemain est : ", jour+1,"Juin",annee)

if mois==7:
    print("La date que vous avez entrée correspond à : ", jour,"Juillet",annee)
    print("")
    if jour==31:
        print("La date du lendemain est : ","1","Août",annee)
    else:
        print("La date du lendemain est : ", jour+1,"Juillet",annee)

if mois==8:
    print("La date que vous avez entrée correspond à : ", jour,"Août",annee)
    print("")
    if jour==31:
        print("La date du lendemain est : ","1","Septembre",annee)
    else:
        print("La date du lendemain est : ", jour+1,"Août",annee)

if mois==9:
    print("La date que vous avez entrée correspond à : ", jour,"Septembre",annee)
    print("")
    if jour==30:
        print("La date du lendemain est : ","1","Octobre",annee)
    else:
        print("La date du lendemain est : ", jour+1,"Septembre",annee)

if mois==10:
    print("La date que vous avez entrée correspond à : ", jour,"Octobre",annee)
    print("")
    if jour==31:
        print("La date du lendemain est : ","1","Novembre",annee)
    else:
        print("La date du lendemain est : ", jour+1,"Octobre",annee)

if mois==11:
    print("La date que vous avez entrée correspond à : ", jour,"Novembre",annee)
    print("")
    if jour==30:
        print("La date du lendemain est : ","1","Décembre",annee)
    else:
        print("La date du lendemain est : ", jour+1,"Novembre",annee)
#déc (spécial)
if mois==12:
    print("La date que vous avez entrée correspond à : ", jour,"Décembre",annee)
    print("")
    if jour==31:
        print("La date du lendemain est : ","1","Janvier",annee+1)
    else:
        print("La date du lendemain est : ", jour+1,"Décembre",annee)