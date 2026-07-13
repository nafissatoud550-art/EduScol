# note.py - La classe Note

class Note:
    def __init__(self, cours, valeur):
        """
        Crée une nouvelle note
        - cours : un objet Cours
        - valeur : la note (ex: 15.5)
        """
        self.cours = cours
        self.valeur = valeur
    
    def __str__(self):
        return f"{self.cours.nom} : {self.valeur}/20"