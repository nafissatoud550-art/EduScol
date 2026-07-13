# etudiant.py - La classe Etudiant (inchangée)

class Etudiant:
    def __init__(self, nom, prenom):
        self.nom = nom
        self.prenom = prenom
        self.notes = []
    
    def ajouter_note(self, note):
        self.notes.append(note)
    
    def moyenne(self):
        if len(self.notes) == 0:
            return 0
        total = 0
        for note in self.notes:
            total += note.valeur
        return total / len(self.notes)
    
    def __str__(self):
        return f"{self.prenom} {self.nom} - Moyenne : {self.moyenne():.2f}/20"