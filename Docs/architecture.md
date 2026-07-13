# Architecture du projet EduScol

## Choix des classes

- **Etudiant** : représente un élève avec son nom, prénom et ses notes
- **Cours** : représente une matière enseignée par un professeur
- **Note** : associe un cours à une valeur (note sur 20)

## L'algorithme de tri

Le classement des étudiants utilise un **tri par sélection** codé à la main. Voici comment il fonctionne :

1. On parcourt la liste des étudiants
2. À chaque étape, on cherche celui qui a la plus grande moyenne
3. On le place en tête de la liste (par échange)
4. On recommence pour la position suivante

## Communication entre les fichiers

- `main.py` utilise les fonctions de `gestion.py`
- `gestion.py` utilise les classes de `etudiant.py`, `cours.py` et `note.py`
- Les données sont stockées en mémoire dans des listes Python
- (Étape 2 : on remplacera les listes par une base de données SQL)
