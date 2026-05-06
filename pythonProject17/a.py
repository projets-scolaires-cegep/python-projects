class Personnage:
    def __init__(self):
        self.__nom = ''
        self.__classe = ''
        self.__race = ''
        self.__vie = 100
        self.__force = 0
        self.__intelligence = 0
        self.__agilete = 0
        self.__charisme = 0

    @property
    def vie(self):
        return self.__vie

    @vie.setter
    def vie(self, valeur):
        self.__vie = max(0, valeur)

    @property
    def force(self):
        return self.__force

    @force.setter
    def force(self, valeur):
        self.__force = valeur

    @property
    def intelligence(self):
        return self.__intelligence

    @intelligence.setter
    def intelligence(self, valeur):
        self.__intelligence = valeur

    def attaquer(self, cible):
        cible.vie -= self.__force
        print(f'Vous avez fait {self.__force} dégâts.')

    def proteger(self):
        self.__agilete += 5
        self.__force += 5
        print('Vous vous mettez en garde et gagnez 5 agileté et 5 force pour vous défendre')

    def invoquer(self, cible):
        cible.vie -= self.__intelligence
        print(f'Vous invoquez un sort et vous avez fait {self.__intelligence} dégâts magique')

    def afficher(self):
        return (self.__nom, self.__classe, self.__race, self.__vie,
                self.__force, self.__intelligence, self.__agilete, self.__charisme)


class Arme:
    def __init__(self):
        self.__nom = ''
        self.__durabilite = 0
        self.__dommage = 0
        self.__poids = 0
        self.__portee = 0
        self.__enchantement = ''

    @property
    def nom(self):
        return self.__nom

    def nommer(self):
        self.__nom = input('Entrez le nom de votre arme: ')

    def reparer(self):
        pts = int(input('Points de durabilité à réparer: '))
        self.__durabilite += pts

    def afficher(self):
        return (self.__nom, self.__durabilite, self.__dommage,
                self.__poids, self.__portee, self.__enchantement)