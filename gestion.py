# gestion.py - Fonctions pour gérer les listes

def ajouter_etudiant(liste_etudiants, nom, prenom):
    from etudiant import Etudiant
    nouvel_etudiant = Etudiant(nom, prenom)
    liste_etudiants.append(nouvel_etudiant)
    print(f"✅ Étudiant {prenom} {nom} ajouté !")
    return liste_etudiants

def ajouter_cours(liste_cours, nom, professeur):
    from cours import Cours
    nouveau_cours = Cours(nom, professeur)
    liste_cours.append(nouveau_cours)
    print(f"✅ Cours {nom} ajouté !")
    return liste_cours

def lister_cours(liste_cours):
    if len(liste_cours) == 0:
        print("❌ Aucun cours enregistré.")
        return
    
    print("\n=== LISTE DES COURS ===")
    for i, cours in enumerate(liste_cours):
        print(f"{i+1}. {cours}")

def lister_etudiants(liste_etudiants):
    if len(liste_etudiants) == 0:
        print("❌ Aucun étudiant enregistré.")
        return
    
    print("\n=== LISTE DES ÉTUDIANTS ===")
    for i, etudiant in enumerate(liste_etudiants):
        print(f"{i+1}. {etudiant}")

def tri_par_selection(liste_etudiants):
    n = len(liste_etudiants)
    copie = liste_etudiants.copy()
    
    for i in range(n):
        max_idx = i
        for j in range(i + 1, n):
            if copie[j].moyenne() > copie[max_idx].moyenne():
                max_idx = j
        copie[i], copie[max_idx] = copie[max_idx], copie[i]
    
    return copie

def afficher_classement(liste_etudiants):
    if len(liste_etudiants) == 0:
        print("❌ Aucun étudiant à classer.")
        return
    
    classement = tri_par_selection(liste_etudiants)
    print("\n=== CLASSEMENT ===")
    for i, etudiant in enumerate(classement):
        print(f"{i+1}. {etudiant}")