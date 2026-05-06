
class Appareil:
    def __init__(self,fabricant,modele,noSerie,cpu,stockage):
        self.fabricant=fabricant
        self.modele=modele
        self.noSerie=noSerie
        self.cpu=cpu
        self.stockage=stockage

    def afficher(self):
        s= "Fabricant:{}\nModèle:{}:\nNuméro de série:{}\nCPU:{}\nStockage:{}".format(self.fabricant,self.modele,self.noSerie,self.cpu,self.stockage)
        return s

class OrdinateurPortable(Appareil):
    def __init__(self,fabricant,modele,noSerie,cpu,stockage,ram,dimEcran):
        super().__init__(fabricant,modele,noSerie,cpu,stockage)
        self.ram=ram
        self.dimEcran=dimEcran

    def afficher(self):
        s=super().afficher() + "RAM:{}\nDimensions écran:{}\n".format(self.ram,self.dimEcran)
        return s


class Telephone(Appareil):
    def __init__(self, fabricant, modele, noSerie, cpu, stockage, dimEcran, imei):
        super().__init__(fabricant, modele, noSerie, cpu, stockage)
        self.dimEcran = dimEcran
        self.imei = imei
    def afficher(self):
        s = super().afficher() + "IMEI:{}\nDimensions écran:{}\n".format(self.imei, self.dimEcran)
        return s

class Serveur(Appareil):
    def __init__(self, fabricant, modele, noSerie, cpu, stockage, ram):
        super().__init__(fabricant, modele, noSerie, cpu, stockage)
        self.ram = ram
    def afficher(self):
        s = super().afficher() + "RAM:{}".format(self.ram)
        return s