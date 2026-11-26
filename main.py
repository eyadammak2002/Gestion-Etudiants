from etudiant import Etudiant
from note import Note

def afficher_message():
    print("Bienvenue")

etudiant = Etudiant("Dammak", "Eya")
note = Note("Python", 18)

afficher_message()
etudiant.afficher()
note.afficher()