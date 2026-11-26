from note import Note, ajouter_note, afficher_notes, calculer_moyenne

def afficher_message():
    print("Bienvenue")

ajouter_note(Note("Python", 18))
ajouter_note(Note("Java", 16))

afficher_message()
afficher_notes()

print("Moyenne :", calculer_moyenne())

def afficher_message():
    print("Bienvenue dans la gestion des étudiants")