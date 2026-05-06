from a import Personnage, Arme

hero = Personnage()
ennemi = Personnage()

hero._Personnage__nom = "Alex"
hero._Personnage__classe = "Guerrier"
hero._Personnage__race = "Humain"
hero._Personnage__force = 15
hero._Personnage__intelligence = 5
hero._Personnage__agilete = 10
hero._Personnage__charisme = 8

ennemi._Personnage__nom = "Goblin"
ennemi._Personnage__classe = "Classe de goblin"
ennemi._Personnage__race = "Gobelin"
ennemi._Personnage__force = 8
ennemi._Personnage__intelligence = 2
ennemi._Personnage__agilete = 12
ennemi._Personnage__charisme = 3

epee = Arme()
epee._Arme__nom = "Épée de test"
epee._Arme__durabilite = 50
epee._Arme__dommage = 12
epee._Arme__poids = 5
epee._Arme__portee = 1
epee._Arme__enchantement = "Feu"

print("Avant attaque :", ennemi.afficher())
hero.attaquer(ennemi)
print("Après attaque :", ennemi.afficher())

ennemi.proteger()
hero.invoquer(ennemi)
print("Après sort :", ennemi.afficher())

print("État de l'arme :", epee.afficher())