# gestion_etudiants.py
# Ce fichier contient les fonctions pour gérer les étudiants dans un fichier .txt

import os
from etudiant import Etudiant

FICHIER_ETUDIANTS = "etudiants.txt"

def sauvegarder_etudiant(etudiant):
    """Ajoute un étudiant dans le fichier texte."""
    with open(FICHIER_ETUDIANTS, "a", encoding="utf-8") as f:
        f.write(f"{etudiant.matricule};{etudiant.nom};{etudiant.prenom};{etudiant.promotion};{etudiant.licence};{etudiant.notes}\n")

def charger_etudiants():
    """Charge tous les étudiants depuis le fichier texte."""
    etudiants = []
    if os.path.exists(FICHIER_ETUDIANTS):
        with open(FICHIER_ETUDIANTS, "r", encoding="utf-8") as f:
            for ligne in f:
                matricule, nom, prenom, promotion, licence, notes_str = ligne.strip().split(";")
                notes = eval(notes_str)  # transforme le texte en dictionnaire
                etudiants.append(Etudiant(matricule, nom, prenom, promotion, licence, notes))
    return etudiants

def afficher_tous_les_etudiants():
    """Affiche la liste de tous les étudiants."""
    etudiants = charger_etudiants()
    for etudiant in etudiants:
        print(etudiant)

def rechercher_par_matricule(matricule):
    """Recherche un étudiant par son matricule."""
    etudiants = charger_etudiants()
    for etudiant in etudiants:
        if etudiant.matricule == matricule:
            return etudiant
    return None

def modifier_etudiant(matricule, nouvel_etudiant):
    """Modifie les informations d'un étudiant existant."""
    etudiants = charger_etudiants()
    for i, etudiant in enumerate(etudiants):
        if etudiant.matricule == matricule:
            etudiants[i] = nouvel_etudiant
            break
    _ecrire_tous(etudiants)

def supprimer_etudiant(matricule):
    """Supprime un étudiant du fichier."""
    etudiants = charger_etudiants()
    etudiants = [et for et in etudiants if et.matricule != matricule]
    _ecrire_tous(etudiants)

def _ecrire_tous(etudiants):
    """Réécrit tous les étudiants dans le fichier."""
    with open(FICHIER_ETUDIANTS, "w", encoding="utf-8") as f:
        for etudiant in etudiants:
            f.write(f"{etudiant.matricule};{etudiant.nom};{etudiant.prenom};{etudiant.promotion};{etudiant.licence};{etudiant.notes}\n")
