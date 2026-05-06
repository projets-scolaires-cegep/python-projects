from ex2 import *

ordi = OrdinateurPortable("FabriquantA", "Model123", "SN001", "CPU1", "Stockage1", "RAM1", "Ecran1")
tel = Telephone("FabriquantB", "ModelX", "SN002", "CPU2", "Stockage2", "Ecran2", "IMEI123")
serveur = Serveur("FabriquantC", "Server123", "SN003", "CPU3", "Stockage3", "RAM3")

print("Ordinateur Portable :\n", ordi.afficher())
print("Téléphone :\n", tel.afficher())
print("Serveur :\n", serveur.afficher())