class Compte:
    def __init__(self):
        self._solde = 0

    def deposer(self,montant):
        self._solde += montant

    def retirer(self,montant):
        self._solde -= montant

    def verserInteret(self):
        self._solde = self._solde*1.001

class CompteOperation(Compte):
    def __init__(self):
        super().__init__()

    def faireCheque(self,montant):
        self._solde -= montant

    def verserInteret(self):
        self._solde = self._solde*1.005

class CompteEpargne(Compte):
    def __init__(self):
        super().__init__()

    def verserInteret(self):
        self._solde = self._solde*1.002
