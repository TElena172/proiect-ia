
def verif_cond(col1, rand1, col2, rand2):
    if rand1 == rand2:
        return False
    if abs(rand1-rand2) == abs(col1-col2):
        return False
    return True

def copie_domeniu(domeniu):
    """Face o copie a domeniului, ca sa nu stricam originalul."""
    copie = {}
    for c in domeniu:
        copie[c] = list(domeniu[c])
    return copie

def reducere_domeniu(coloana_curenta, rand_curent, coloane, domeniu):
    for col in coloane:
        for rand in list(domeniu[col]):
            if not verif_cond(coloana_curenta, rand_curent, col, rand):
                domeniu[col].remove(rand)
        if len(domeniu[col]) == 0:
            return None, True
    return domeniu, False


def forward_checking(solutie, col_neatrib, domeniu, solutii, pasi):
    if len(col_neatrib) == 0:
        solutii.append(dict(solutie))
        pasi.append((dict(solutie), copie_domeniu(domeniu),
                     "Solutie gasita! (solutia " + str(len(solutii)) + ")"))
        return

    coloana = col_neatrib[0]

    for rand in domeniu[coloana]:
        verif = True
        for c in solutie:
            if not verif_cond(c, solutie[c], coloana, rand):
                verif = False

        if verif:
            solutie[coloana] = rand
            restul = col_neatrib[1:]
            domeniu_redus = copie_domeniu(domeniu)
            domeniu_nou, vid = reducere_domeniu(coloana, rand, restul, domeniu_redus)
           
            mesaj = "Pun regina pe coloana " + str(coloana + 1) + ", randul " + str(rand + 1) + ". "
            if vid:
                mesaj = mesaj + "Domeniul coloanei marcate cu rosu a ramas gol, deci incerc alt rand."
            else:
                mesaj = mesaj + "Am scos din domenii randurile atacate de ea."
            pasi.append((dict(solutie), domeniu_redus, mesaj))

            if not vid:
                forward_checking(solutie, restul, domeniu_nou, solutii, pasi)

            del solutie[coloana]  


def rezolva(n, obstacole):
    domeniu = {}
    for col in range(n):
        domeniu[col] = [] 
        for rand in range(n):
            if (col, rand) not in obstacole:
                domeniu[col].append(rand)

    solutii = []
    pasi = [({}, copie_domeniu(domeniu), "Start: fiecare coloana are in domeniu toate randurile fara obstacol.")]
    forward_checking({}, list(range(n)), domeniu, solutii, pasi)
    return solutii, pasi