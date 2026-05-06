class Animal:
    def __init__(self,nom,couleur,poids):
        self.nom=nom
        self.couleur=couleur
        self.poids=poids

    def manger(self,qte):
        print(qte*"nom")

    def dormir(self,qte):
        print(qte*"Z")

class Chien(Animal):
    def __init__(self,nom,couleur,poids):
        super().__init__(nom,couleur,poids)

    def aboyer(self):
        print("Wouf")

class Chat(Animal):
    def __init__(self,nom,couleur,poids):
        super().__init__(nom,couleur,poids)

    def miauler(self):
        print("Miaou")
