# etudiant.py
# Ce fichier contient la classe Étudiant qui représente un étudiant et ses informations.

class Etudiant:
    """
    Classe qui représente un étudiant avec ses informations personnelles et ses notes.
    """

    def __init__(self, matricule, nom, prenom, promotion, licence, notes):
        """
        Constructeur pour initialiser un étudiant.
        :param matricule: Identifiant unique de l'étudiant (str)
        :param nom: Nom de famille (str)
        :param prenom: Prénom (str)
        :param promotion: Promotion de l'étudiant (str ou int)
        :param licence: Licence suivie (str ou int)
        :param notes: Dictionnaire avec les notes (ex: {"php": 15, "oracle": 14})
        """
        self.matricule = matricule
        self.nom = nom
        self.prenom = prenom
        self.promotion = promotion
        self.licence = licence
        self.notes = notes

    def __str__(self):
        """
        Retourne une version texte lisible d'un étudiant.
        """
        return f"Matricule: {self.matricule} \nNom: {self.nom} \nPrénom: {self.prenom} \nPromotion: {self.promotion} \nLicence: {self.licence} \nNotes: {self.notes}\n__________________________"