# main.py - Le programme principal avec le menu

from gestion import (
    ajouter_etudiant, 
    ajouter_cours,
    lister_cours,
    lister_etudiants, 
    afficher_classement
)
from note import Note

# Listes globales
etudiants = []
cours = []

def menu():
    """Affiche le menu et retourne le choix de l'utilisateur"""
    print("\n" + "="*40)
    print("     📚 EduScol - Gestion des notes")
    print("="*40)
    print("1. Ajouter un étudiant")
    print("2. Ajouter un cours")
    print("3. Ajouter une note")
    print("4. Voir la liste des étudiants")
    print("5. Voir la liste des cours")
    print("6. Voir le classement")
    print("7. Quitter")
    print("-"*40)
    return input("Votre choix : ")

def ajouter_note():
    """Fonction pour ajouter une note à un étudiant"""
    # Vérifier qu'il y a des étudiants
    if len(etudiants) == 0:
        print("❌ Il n'y a pas d'étudiant. Ajoutez-en d'abord !")
        return
    
    # Vérifier qu'il y a des cours
    if len(cours) == 0:
        print("❌ Il n'y a pas de cours. Ajoutez-en d'abord !")
        return
    
    # Choisir l'étudiant
    print("\nChoisissez l'étudiant :")
    for i, etudiant in enumerate(etudiants):
        print(f"{i+1}. {etudiant.prenom} {etudiant.nom}")
    
    try:
        choix_etudiant = int(input("Numéro de l'étudiant : ")) - 1
        if choix_etudiant < 0 or choix_etudiant >= len(etudiants):
            print("❌ Numéro invalide !")
            return
        
        # Choisir le cours
        print("\nChoisissez le cours :")
        for i, cours_obj in enumerate(cours):
            print(f"{i+1}. {cours_obj}")
        
        choix_cours = int(input("Numéro du cours : ")) - 1
        if choix_cours < 0 or choix_cours >= len(cours):
            print("❌ Numéro invalide !")
            return
        
        valeur = float(input("Note (sur 20) : "))
        
        if valeur < 0 or valeur > 20:
            print("❌ La note doit être entre 0 et 20 !")
            return
        
        # Créer la note et l'ajouter
        nouvelle_note = Note(cours[choix_cours], valeur)
        etudiants[choix_etudiant].ajouter_note(nouvelle_note)
        
        print(f"✅ Note ajoutée pour {etudiants[choix_etudiant].prenom} {etudiants[choix_etudiant].nom} en {cours[choix_cours].nom} !")
        
    except ValueError:
        print("❌ Erreur : veuillez entrer des nombres valides !")

# === PROGRAMME PRINCIPAL ===
print("Bienvenue dans EduScol !")

while True:
    choix = menu()
    
    if choix == "1":
        nom = input("Nom de l'étudiant : ")
        prenom = input("Prénom de l'étudiant : ")
        ajouter_etudiant(etudiants, nom, prenom)
    
    elif choix == "2":
        nom = input("Nom du cours : ")
        professeur = input("Nom du professeur : ")
        ajouter_cours(cours, nom, professeur)
    
    elif choix == "3":
        ajouter_note()
    
    elif choix == "4":
        lister_etudiants(etudiants)
    
    elif choix == "5":
        lister_cours(cours)
    
    elif choix == "6":
        afficher_classement(etudiants)
    
    elif choix == "7":
        print("\n👋 Au revoir !")
        break
    
    else:
        print("❌ Choix invalide, réessayez.")