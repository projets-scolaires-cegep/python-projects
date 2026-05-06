def formatCourriel(a,b,c):
    a,b,c = a.split(","),b.split(","),c.split(",")
    print(a,b,c)

    global c1,c2,c3

    c1 = str(a[1].lower()) + "." + str(a[0].lower()) + "@" + str(a[2].lower())
    c2 = str(b[1].lower()) + "." + str(b[0].lower()) + "@" + str(b[2].lower())
    c3 = str(c[1].lower()) + "." + str(c[0].lower()) + "@" + str(c[2].lower())


def a(chaine):
    s = chaine.lower()
    l=[]
    l=s.split(",")
    prenom = l[1]
    nom = l[0]
    adresse = l[2]

    return(prenom+"."+nom+"@"+adresse)


s1 ="WAAA,Wallace,yahoo.ca"
s2 ="John,David,hotmal.com"
s3 ="Rotir,Octave,gmail.com"
formatCourriel(s1,s2,s3)


c1=a(s1)
c2=a(s2)
c3=a(s3)

print(c1,c2,c3)




