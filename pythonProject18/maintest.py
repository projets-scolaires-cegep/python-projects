from main import UtilisateurLinux

u1 = UtilisateurLinux()
u1.identifiant = "alice"
u1.UID = "1001"
u1.repertoirePerso = "/home/alice"
u1.membreDe = ["users"]

print("Utilisateur :", u1.identifiant)
print("UID :", u1.UID)
print("Répertoire perso :", u1.repertoirePerso)
print("Groupes :", u1.membreDe)

u1.connecter()
print("Alice s'est connectée.")

u1.deconnecter()
print("Alice s'est déconnectée.")

u1.ajouterGroupe("sudo")
print("Après ajout d'un groupe :", u1.membreDe)

u1.supprimerGroupe("users")
print("Après suppression d'un groupe :", u1.membreDe)

print("UID récupéré :", u1.getUID())