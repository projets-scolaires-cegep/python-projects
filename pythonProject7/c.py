chaine=input("Saisir la chaine de charactère:")
print(chaine.count("("))
print(chaine.count(")"))
def chaine_parentheses():
    global x
    if chaine.count("(")==chaine.count(")"):
        x=True
    else:
        x=False
    return x
chaine_parentheses()
print(x)


