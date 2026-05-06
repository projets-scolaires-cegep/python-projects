import math


class Personne:
    def __init__(self):
        self.nom=""
        self.age=0

class Cercle:
    def __init__(self,ray):
        self.rayon=float(ray)

    def set_rayon(self,a):
        self.rayon=a

    def get_rayon(self):
        print("La mesure du rayon est de",self.rayon,"cm")

    def calcul_perimetre(self):
        return (str(2*self.rayon*math.pi)+" cm")

    x=property(fget=get_rayon,fset=set_rayon)
