def trouverDiviseurs(n):
    # Exemple: pour trouver les diviseurs de 10 on prend tous les
    # nombres "n" entre 0 et 10 (exlcus) et pour chacun on fait
    # 10 / n. S'il reste 0 Ã  la division c'est un diviseur
    lResultats = []
    i = 1 #chg
    # Pour tous les nombres entre 1 et n
    while i <= n:#chg
        # Si on peut diviser n par ce nombre sans reste
        if n == 1:
            lResultats.append(i)
            lResultats.append(i)
        if n % i == 0:
            # C'est un diviseur de n (on l'ajoute aux rÃ©sultats)
            lResultats.append(i)
        i += 1
    return lResultats

def trouverNombresPremiers(i,j):
    lResultats = []
    # Pour chaque nombre entre i et j,
    while i < j:
        # faire la liste de ses diviseurs
        lDivi = trouverDiviseurs(i)
        # Si cette liste ne contient que 2 Ã©lÃ©ments (1 et le nombre)
        if len(lDivi) == 2:
            # alors il est premier (on l'ajoute aux rÃ©sultats)
            lResultats.append(i)
        i += 1
    return lResultats
