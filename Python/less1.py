tab = [10, 15, 3, 14]


def moyenne(tab):
    som = 0
    for nbre in tab:
        som += nbre
        moy = som / len(tab)
    return moy

print(moyenne(tab))

#notes_max
def note_max(notes):
    maxe = 0
    for note in notes:
        if note > maxe:
            maxe = note
    return maxe


#sup à 10
def nb_reussites(notes):
    nbre_note = 0
    for note in notes:
        if note >= 10 : 
            nbre_note += 1
    return nbre_note


def statistiques_notes(tab):
    if len(tab) == 0:
        return None
    return {
        "moyenne" : moyenne(tab),
        "max" : note_max(tab),
        "reussites" : nb_reussites(tab),
        "min" : note_min(tab),
    }




