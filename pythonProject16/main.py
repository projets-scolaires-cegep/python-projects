
class Personne:
    def __init__(self,prenom,nom,gender):
        self.prenom=prenom
        self.nom=nom
        self.gender=gender

    def __str__(self):
        return self.nom +"\n"+ self.prenom +"\n" + self.gender

class Employe(Personne):
    def __init__(self,prenom,nom,gender,matricule):
        super().__init__(prenom,nom,gender)
        self.matricule=matricule

    def __str__(self):
        return super().__str__()+ "\n" + str(self.matricule)
