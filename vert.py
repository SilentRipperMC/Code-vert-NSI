alphabet = "abcdefghiklmnopqrstuvwxyz"

# --- Création de la grille --- #

def creer_grille(cle):
    lettres = []

    # Ajout des lettres de la clé en évitant les répétitions
    for l in cle:
        if l not in lettres:
            lettres.append(l)

    # ajout des lettres de l'alphabet restantes
    for l in alphabet:
        if l not in lettres:
            lettres.append(l)

    #Création de la grille 5x5
    grille = []
    index = 0
    for i in range(5):
        ligne = []
        for j in range(5):
            ligne.append(lettres[index])
            index += 1
        grille.append(ligne)
    return grille



# --- Trouver la position d'une lettre dans une grille --- #

def trouver(grille, lettre):
    for i in range(5):
        for j in range(5):
            if grille[i][j] == lettre:
                return (i, j)



# --- Création des 4 carrés --- #

def quatre_carres(message, cle1, cle2, cle3, cle4):
    g1 = creer_grille(cle1)
    g2 = creer_grille(cle2)
    g3 = creer_grille(cle3)
    g4 = creer_grille(cle4)

    ponctuation = " ,.''?"
    
    # Vérifier si le dernier caractère est un spécial
    last_char = message[-1] if message else ''
    last_is_special_caractere = (last_char == 'j' or last_char in ponctuation)
    
    # Extraire les lettres et enregistrer les positions des caractères spéciaux
    letters = []
    caracteres_speciaux = []
    for char in message:
        if char == 'j' or char in ponctuation:
            caracteres_speciaux.append((len(letters), char))
        elif char in alphabet:
            letters.append(char)

    # Traiter les doubles et construire la table de correspondance
    lettres_traitees = []
    table_correspondance = []
    i = 0
    while i < len(letters):
        table_correspondance.append(len(lettres_traitees))
        lettres_traitees.append(letters[i])
        if i + 1 < len(letters) and letters[i] == letters[i + 1]:
            lettres_traitees.append('x')
        i += 1
    table_correspondance.append(len(lettres_traitees))
    
    # Compléter avec une lettre si nombre impair
    if len(lettres_traitees) % 2 == 1:
        if lettres_traitees[-1] == 'x':
            lettres_traitees.append('v')
        else:
            lettres_traitees.append('x')
    
    # Former les bigrammes
    bigrammes = [''.join(lettres_traitees[i:i+2]) for i in range(0, len(lettres_traitees), 2)]
    
    # Encoder les bigrammes
    encoded = []
    for bg in bigrammes:
        l1, c1 = trouver(g1, bg[0])
        l2, c2 = trouver(g4, bg[1])
        encoded.append(g2[l1][c2])
        encoded.append(g3[l2][c1])
    
    # Convertir les positions des caractères spéciaux
    speciaux_apres_traitement = []
    for i, (letters_before, char) in enumerate(caracteres_speciaux):
        is_last_special_caractere = (i == len(caracteres_speciaux) - 1) and last_is_special_caractere
        if letters_before == len(letters) and is_last_special_caractere:
            proc_pos = len(encoded)
        else:
            proc_pos = table_correspondance[letters_before]
        speciaux_apres_traitement.append((proc_pos, char))
    
    # Construire le résultat
    result = []
    indice_special = 0
    for i in range(len(encoded)):
        while indice_special < len(speciaux_apres_traitement) and speciaux_apres_traitement[indice_special][0] == i:
            result.append(speciaux_apres_traitement[indice_special][1])
            indice_special += 1
        result.append(encoded[i])
    
    while indice_special < len(speciaux_apres_traitement):
        result.append(speciaux_apres_traitement[indice_special][1])
        indice_special += 1
    
    return ''.join(result)



# --- Programme principal --- #

cle1 = input("Donnez la clé 1 : ")
cle2 = input("Donnez la clé 2 : ")
cle3 = input("Donnez la clé 3 : ")
cle4 = input("Donnez la clé 4 : ")
message = input("Donnez le message à coder : ")

print(quatre_carres(message, cle1, cle2, cle3, cle4))
