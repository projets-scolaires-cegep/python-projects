class UtilisateurLinux:
    def __init__(self):
        self.identifiant = ""
        self.UID = ""
        self.repertoirePerso = ""
        self.membreDe = []

    def connecter(self):
        print(f"{self.identifiant} s'est connectée.")

    def deconnecter(self):
        print(f"{self.identifiant} s'est déconnectée.")

    def getUID(self):
        print(f"UID récupéré : {self.UID}")
        return self.UID

    def ajouterGroupe(self, groupe):
        if groupe not in self.membreDe:
            self.membreDe.append(groupe)
        print(f"Après ajout d'un groupe : {self.membreDe}")

    def supprimerGroupe(self, groupe):
        if groupe in self.membreDe:
            self.membreDe.remove(groupe)
        print(f"Après suppression d'un groupe : {self.membreDe}")

########################

