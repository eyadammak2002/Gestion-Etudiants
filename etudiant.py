class Etudiant:
    def __init__(self, nom, prenom):
        self.nom = nom
        self.prenom = prenom

    def afficher(self):
        print(f"Étudiant : {self.nom} {self.prenom}")