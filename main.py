from etudiant import Etudiant, ajouter_etudiant, supprimer_etudiant, afficher_etudiants


def afficher_message():
    print("Bienvenue dans la gestion des étudiants !")


ajouter_etudiant(Etudiant("Dammak", "Eya"))
ajouter_etudiant(Etudiant("Ali", "Ahmed"))

afficher_message()

print("\nListe des étudiants :")
afficher_etudiants()

supprimer_etudiant("Ali")

print("\nAprès suppression :")
afficher_etudiants()