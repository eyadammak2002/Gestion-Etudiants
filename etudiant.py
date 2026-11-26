class Etudiant:
    def __init__(self, nom, prenom):
        self.nom = nom
        self.prenom = prenom

    def afficher(self):
        print(f"Étudiant : {self.nom} {self.prenom}")


etudiants = []


def ajouter_etudiant(etudiant):
    etudiants.append(etudiant)


def supprimer_etudiant(nom):
    global etudiants
    etudiants = [e for e in etudiants if e.nom != nom]


def afficher_etudiants():
    for e in etudiants:
        e.afficher()