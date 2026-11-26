class Note:
    def __init__(self, matiere, valeur):
        self.matiere = matiere
        self.valeur = valeur

    def afficher(self):
        print(f"{self.matiere} : {self.valeur}")


notes = []

def ajouter_note(note):
    notes.append(note)

def afficher_notes():
    for note in notes:
        note.afficher()

def calculer_moyenne():
    if not notes:
        return 0

    return sum(n.valeur for n in notes) / len(notes)