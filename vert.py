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
                return (i,j)



# --- Compter les indices et éléments d'une séquence --- #

def compter(sequence):
    result = []
    i = 0
    for elem in sequence:
        result.append((i, elem))
        i += 1
    return result



# --- Création des 4 carrés --- #

def quatre_carres(message, cle1, cle2, cle3, cle4):
    g1 = creer_grille(cle1)
    g2 = creer_grille(cle2)
    g3 = creer_grille(cle3)
    g4 = creer_grille(cle4)

    # On sauvegarde les positions des 'j' et de la ponctuation pour les remettre à la fin, après avoir tout crypté
    ponctuation = " ,.’?"
    positions_specials = [(i, l) for i, l in compter(message) if l == 'j' or l in ponctuation]

    # Retirer les 'j' et la ponctuation du message
    msg = ''.join([l for l in message if l in alphabet])
    
    # S'il reste une lettre seule à la fin on met un x ou un v si c'est déjà un x
    if len(msg) % 2 == 1:
        if msg[-1] == "x":
            msg += "v"
        else:
            msg += "x"

    # Former les bigrammes
    i = 0
    bigrammes = []
    while i < len(msg):
        a = msg[i]
        if i+1 < len(msg):
            b = msg[i+1]
            if a == b:
                b = "x"
                i += 1
            else:
                i += 2
        else:
            b = "x"
            i += 1
        bigrammes.append(a+b)

    # Cryptage des bigrammes
    code_list = []
    for bigramme in bigrammes:
        l1,c1 = trouver(g1,bigramme[0])
        l2,c2 = trouver(g4,bigramme[1])
        lettre1 = g2[l1][c2]
        lettre2 = g3[l2][c1]
        code_list.append(lettre1)
        code_list.append(lettre2)

    # Remettre les 'j' aux bonnes positions
    for pos, char in positions_specials:
        code_list.insert(pos, char)

    #Former le message codé final
    code = ''.join(code_list)
    return code

cle1 = input("Donnez la clé 1 : ")
cle2 = input("Donnez la clé 2 : ")
cle3 = input("Donnez la clé 3 : ")
cle4 = input("Donnez la clé 4 : ")
message = input("Donnez le message à coder : ")

print(quatre_carres(message, cle1, cle2, cle3, cle4))