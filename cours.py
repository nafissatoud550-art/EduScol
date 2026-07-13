# cours.py - La classe Cours

class Cours:
    def __init__(self, nom, professeur):
        """
        Crée un nouveau cours
        - nom : le nom du cours (ex: "Mathématiques")
        - professeur : le nom du prof (ex: "M. Martin")
        """
        self.nom = nom
        self.professeur = professeur
    
    def __str__(self):
        return f"{self.nom} (prof : {self.professeur})"