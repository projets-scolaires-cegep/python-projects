from math import pi

class Forme:
    def __init__(self,x,y,t,cotes):
        self.cordX=x
        self.cordY=y
        self.taille=t
        self.ncotes=cotes

    def perimetre(self):
        return self.taille*self.ncotes

    def aire(self):
        raise NotImplementedError("La méthode perimetre() n'est pas implémentée dans Forme")
class Cercle(Forme):
    def __init__(self,x,y,rayon):
        super().__init__(x,y,rayon,1)

    def perimetre(self,rayon):
        return 2*pi*rayon

    def aire(self,rayon):
        return pi*(rayon**2)

class Carre(Forme):
    def __init__(self,x,y,tailleCote):
        super().__init__(x,y,tailleCote,4)

    def aire(self,cote):
        return cote**2