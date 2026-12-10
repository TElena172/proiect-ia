
def verif_cond(col1, rand1, col2, rand2):
    if rand1 == rand2:
        return False
    if abs(rand1-rand2) == abs(col1-col2):
        return False
    return True


def reducere_domeniu(coloana_curenta, rand_curent, coloane, domeniu):
    for col in coloane:
        for rand in list(domeniu[col]):
            if not verif_cond(coloana_curenta, rand_curent, col, rand):
                domeniu[col].remove(rand)
        if len(domeniu[col]) == 0:
            return None, True
    return domeniu, False


def forward_checking(solutie, col_neatrib, domeniu, solutii):
    if len(col_neatrib) == 0:
        solutii.append(dict(solutie))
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
            domeniu_nou = {}
            for c in domeniu:
                domeniu_nou[c] = list(domeniu[c])

            domeniu_nou, vid = reducere_domeniu(coloana, rand, restul, domeniu_nou)
            if not vid:
                forward_checking(solutie, restul, domeniu_nou, solutii)

            del solutie[coloana] 


def rezolva(n):
    domeniu = {}
    for col in range(n):
        domeniu[col] = list(range(n)) 

    solutii = []
    forward_checking({}, list(range(n)), domeniu, solutii)
    return solutii