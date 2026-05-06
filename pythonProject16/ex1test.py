from ex1 import *

chat = Chat("Félix", "tigré", 5.6)
chien = Chien("Blacky", "noir", 7.6)

print("Chat :", chat.nom, chat.couleur, chat.poids, "kg")
print("Chien :", chien.nom, chien.couleur, chien.poids, "kg")

chat.miauler()
chien.aboyer()

chat.manger(3)
chien.manger(2)

chat.dormir(4)
chien.dormir(5)