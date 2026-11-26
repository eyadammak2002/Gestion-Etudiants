from etudiant import Etudiant, ajouter_etudiant, supprimer_etudiant, afficher_etudiants

def afficher_message():
    print("Bienvenue")

ajouter_etudiant(Etudiant("Dammak", "Eya"))
ajouter_etudiant(Etudiant("Ali", "Ahmed"))

afficher_message()
afficher_etudiants()

supprimer_etudiant("Ali")
print("Après suppression :")
afficher_etudiants()