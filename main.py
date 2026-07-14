# =============================================================================
# SUNU SANTÉ — Application Principale
# Fichier : main.py
# Rôle : Point d'entrée de l'application. Les données sont désormais
#        stockées de façon persistante dans une base de données MySQL
#        (voir db.py et schema.sql).
# =============================================================================

from db import get_connection
from patients import menu_patients
from consultations import enregistrer_consultation, afficher_consultations, consultations_par_patient
from statistiques import menu_statistiques


def menu_principal():
    # --- Vérification de la connexion à MySQL au démarrage ---
    conn = get_connection()
    if conn is None:
        print("Fin du programme : impossible de continuer sans connexion à la base de données.")
        return
    conn.close()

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
            menu_patients()

        elif choix == "2":
            enregistrer_consultation()

        elif choix == "3":
            afficher_consultations()

        elif choix == "4":
            saisie = input("Entrez l'ID du patient pour voir son historique : ").strip()
            if saisie.isdigit():
                id_patient = int(saisie)
                consultations_par_patient(id_patient)
            else:
                print("⚠ Veuillez entrer un ID valide (nombre entier).")

        elif choix == "5":
            menu_statistiques()

        elif choix == "6":
            print("\nMerci d'avoir utilisé SUNU SANTÉ. Au revoir !")
            break

        else:
            print("⚠ Choix invalide. Veuillez choisir un numéro entre 1 et 6.")


# Lancement officiel de l'application globale
if __name__ == "__main__":
    menu_principal()
