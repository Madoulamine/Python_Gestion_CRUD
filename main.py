# main.py
# Programme principal avec menu (switch case simulé avec match-case en Python 3.10+)

from etudiant import Etudiant
import gestion_etudiants as gestion

def main():
    while True:
        print("\n============================ Menu Gestion Étudiants ============================")
        print("\t1. Ajouter un étudiant")
        print("\t2. Modifier un étudiant")
        print("\t3. Supprimer un étudiant")
        print("\t4. Afficher un étudiant par matricule")
        print("\t5. Afficher tous les étudiants")
        print("\t0. Quitter")

        choix = input("Votre choix: ")

        match choix:
            case "1":
                print('\tEntrez les informations de l\'étudiant:')
                matricule = input("Matricule: ")
                nom = input("Nom: ")
                prenom = input("Prénom: ")
                promotion = input("Promotion: ")
                licence = input("Licence: ")
                notes = {
                    "Linux": float(input("Note Linux: ")),
                    "JavaScript": float(input("Note JavaScript: ")),
                    "Python": float(input("Note Python: ")),
                    "Oracle": float(input("Note Oracle: "))
                }
                etu = Etudiant(matricule, nom, prenom, promotion, licence, notes)
                gestion.sauvegarder_etudiant(etu)
                print('\t____________________________________')
                print("\t✅ Étudiant ajouté avec succès.")
                print('\t____________________________________\n')

            case "2":
                matricule = input("Matricule de l'étudiant à modifier: ")
                etu_exist = gestion.rechercher_par_matricule(matricule)
                if etu_exist:
                    nom = input("Nom: ")
                    prenom = input("Prénom: ")
                    promotion = input("Promotion: ")
                    licence = input("Licence: ")
                    notes = {
                        "Linux": float(input("Note Linux: ")),
                        "JavaScript": float(input("Note JavaScript: ")),
                        "Python": float(input("Note Python: ")),
                        "Oracle": float(input("Note Oracle: "))
                    }
                    nouveau = Etudiant(matricule, nom, prenom, promotion, licence, notes)
                    gestion.modifier_etudiant(matricule, nouveau)
                    print('\t____________________________________')
                    print("\tÉtudiant modifié avec succès.")
                    print('\t____________________________________\n')
                else:
                    print("\tÉtudiant non trouvé.")

            case "3":
                matricule = input("Matricule de l'étudiant à supprimer: ")
                gestion.supprimer_etudiant(matricule)
                print('\t__________________________________')
                print("\tÉtudiant supprimé.")
                print('\t__________________________________\n')

            case "4":
                matricule = input("Matricule: ")
                etu = gestion.rechercher_par_matricule(matricule)
                if etu:
                    print(etu)
                else:
                    print('\t__________________________________')
                    print("\tÉtudiant introuvable.")
                    print('\t__________________________________')

            case "5":
                print("\n\tListe de tous les étudiants:")
                gestion.afficher_tous_les_etudiants()

            case "0":
                print("\tFin du programme.🔚")
                print("\n")
                break

            case _:
                print("\tChoix invalide.")
                print("\n")

if __name__ == "__main__":
    main()
