# =============================================================================
# SUNU SANTÉ — Application Principale
# Fichier : main.py
# Rôle : Point d'entrée de l'application, centralise les données et gère le menu global.
# =============================================================================

# Importation des modules et de leurs fonctions respectives
from patients import menu_patients
from consultations import enregistrer_consultation, afficher_consultations, consultations_par_patient
from statistiques import menu_statistiques 

def menu_principal():
    # Centralisation de la base de données en mémoire vive (listes partagées)
    base_patients = []
    base_consultations = []

    while True:
        print("\n" + "=" * 50)
        print("          S Y S T È M E   S U N U   S A N T É")
        print("=" * 50)
        print("1. Accéder au Menu Patients (Ajout, Recherche...)")
        print("2. Enregistrer une nouvelle consultation")
        print("3. Afficher toutes les consultations")
        print("4. Voir l'historique des consultations d'un patient")
        print("5. Accéder au Menu Statistiques (Tranches d'âge, Fiches...)")
        print("6. Quitter l'application")
        print("=" * 50)
        
        choix = input("Votre choix : ").strip()

        if choix == "1":
            # On envoie la liste centrale au sous-menu pour la remplir
            menu_patients(base_patients)

        elif choix == "2":
            # On passe les deux listes pour lier la consultation à un patient existant
            enregistrer_consultation(base_consultations, base_patients)

        elif choix == "3":
            afficher_consultations(base_consultations)

        elif choix == "4":
            saisie = input("Entrez l'ID du patient pour voir son historique : ").strip()
            if saisie.isdigit():
                id_patient = int(saisie)
                consultations_par_patient(base_consultations, id_patient)
            else:
                print("⚠ Veuillez entrer un ID valide (nombre entier).")

        elif choix == "5":
            # On envoie les données récoltées au module de la personne D
            menu_statistiques(base_patients, base_consultations)

        elif choix == "6":
            print("\nMerci d'avoir utilisé SUNU SANTÉ. Au revoir !")
            break

        else:
            print("⚠ Choix invalide. Veuillez choisir un numéro entre 1 et 6.")

# Lancement officiel de l'application globale
if __name__ == "__main__":
    menu_principal()