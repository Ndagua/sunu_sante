# =============================================================================
# SUNU SANTÉ — Module de gestion des consultations
# Fichier : consultations.py
# Role : Implémenter l'enregistrement et l'affichage des consultations, en les reliant aux patients créés par le
# module patients.py.
# =============================================================================
from datetime import datetime
from structures import creer_consultation  # Utilisation de la structure officielle


# -----------------------------------------------------------------------------
# Fonction 1 : Enregistrer une consultation
# -----------------------------------------------------------------------------

def enregistrer_consultation(liste_consultations, liste_patients):
    """
    Crée une nouvelle consultation pour un patient existant et l'ajoute
    à liste_consultations.

    Paramètres :
        liste_consultations (list) : la liste de toutes les consultations
        liste_patients      (list) : la liste de tous les patients enregistrés

    Retourne :
        None  (la liste est modifiée en place)
    """

    # --- Vérifier qu'il existe au moins un patient ---
    if not liste_patients:
        print("\n⚠  Aucun patient enregistré. Veuillez d'abord ajouter un patient.\n")
        return

    # --- Afficher la liste des patients disponibles ---
    print("\n" + "=" * 50)
    print("       ENREGISTREMENT D'UNE CONSULTATION")
    print("=" * 50)
    print("\nPatients disponibles :")
    print(f"  {'ID':<6} {'Nom':<20} {'Âge':<6} {'Sexe'}")
    print("  " + "-" * 38)
    for p in liste_patients:
        # Correspondance avec la clé "id" de structures.py et patients.py
        print(f"  {p['id']:<6} {p['nom']:<20} {p['age']:<6} {p['sexe']}")

    # --- Demander l'ID du patient ---
    while True:
        saisie = input("\nEntrez l'ID du patient : ").strip()
        if not saisie.isdigit():
            print("⚠  Veuillez entrer un nombre entier.")
            continue
        id_patient = int(saisie)

        # Chercher le patient dans la liste
        patient_trouve = None
        for p in liste_patients:
            if p["id"] == id_patient:
                patient_trouve = p
                break

        if patient_trouve is None:
            print(f"⚠  Aucun patient avec l'ID {id_patient}. Réessayez.")
        else:
            break

    # --- Saisir le motif de consultation ---
    while True:
        motif = input("Motif de consultation : ").strip()
        if motif == "":
            print("⚠  Le motif ne peut pas être vide.")
        else:
            break

    # --- Horodatage automatique ---
    date_heure = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # --- Utilisation de la fonction du module structures.py ---
    # L'id_consultation est généré automatiquement à l'intérieur de cette fonction
    nouvelle_consultation = creer_consultation(id_patient, motif, date_heure)
    
    # On ajoute dynamiquement le nom du patient pour faciliter les affichages
    nouvelle_consultation["nom_patient"] = patient_trouve["nom"]

    liste_consultations.append(nouvelle_consultation)

    print(f"\n✅ Consultation enregistrée avec succès le {date_heure}.")
    print("=" * 50 + "\n")


# -----------------------------------------------------------------------------
# Fonction 2 : Afficher toutes les consultations
# -----------------------------------------------------------------------------

def afficher_consultations(liste_consultations):
    """
    Affiche toutes les consultations enregistrées sous forme de tableau texte.
    """
    print("\n" + "=" * 70)
    print("               LISTE DE TOUTES LES CONSULTATIONS")
    print("=" * 70)

    if not liste_consultations:
        print("  Aucune consultation enregistrée pour le moment.")
        print("=" * 70 + "\n")
        return

    print(f"  {'ID':<5} {'Patient':<20} {'Motif':<25} {'Date & Heure'}")
    print("  " + "-" * 66)

    for c in liste_consultations:
        print(
            f"  {c['id_consultation']:<5} "
            f"{c.get('nom_patient', 'Inconnu'):<20} "
            f"{c['motif']:<25} "
            f"{c['date']}"
        )

    print("=" * 70)
    print(f"  Total : {len(liste_consultations)} consultation(s) enregistrée(s).")
    print("=" * 70 + "\n")


# -----------------------------------------------------------------------------
# Fonction 3 : Historique d'un patient donné
# -----------------------------------------------------------------------------

def consultations_par_patient(liste_consultations, id_patient):
    """
    Affiche toutes les consultations d'un patient identifié par son ID.
    """
    historique = [c for c in liste_consultations if c["id_patient"] == id_patient]

    print("\n" + "=" * 60)
    print(f"   HISTORIQUE DES CONSULTATIONS — Patient ID {id_patient}")
    print("=" * 60)

    if not historique:
        print(f"  Aucune consultation trouvée pour le patient ID {id_patient}.")
        print("=" * 60 + "\n")
        return historique

    nom = historique[0].get("nom_patient", "Inconnu")
    print(f"  Patient : {nom}  |  {len(historique)} consultation(s)\n")
    print(f"  {'#':<5} {'Motif':<30} {'Date & Heure'}")
    print("  " + "-" * 54)

    for i, c in enumerate(historique, start=1):
        print(f"  {i:<5} {c['motif']:<30} {c['date']}")

    print("=" * 60 + "\n")
    return historique


# =============================================================================
# TESTS MANUELS (exécutés uniquement si ce fichier est lancé directement)
# =============================================================================

if __name__ == "__main__":

    # Jeu de données de test simulant les structures officielles de structures.py
    patients_test = [
        {"id": 1, "nom": "Fatou Diallo",   "age": 34, "sexe": "F"},
        {"id": 2, "nom": "Moussa Ndiaye",  "age": 45, "sexe": "M"},
        {"id": 3, "nom": "Aminata Sow",    "age": 28, "sexe": "F"},
    ]

    consultations_test = []

    print("=" * 60)
    print("   TEST DU MODULE consultations.py — SUNU SANTÉ")
    print("=" * 60)

    # Test 1 : cas sans patient
    print("\n[Test 1] Enregistrement sans patient :")
    enregistrer_consultation(consultations_test, [])

    # Test 2 : ajout de consultations via le module structures.py
    print("[Test 2] Ajout de consultations fictives...")
    
    c1 = creer_consultation(1, "Fièvre", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    c1["nom_patient"] = "Fatou Diallo"
    
    c2 = creer_consultation(2, "Douleurs abdominales", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    c2["nom_patient"] = "Moussa Ndiaye"
    
    consultations_test.extend([c1, c2])
    print("  2 consultations ajoutées avec succès via structures.py.")

    # Test 3 : affichage global
    print("\n[Test 3] Affichage de toutes les consultations :")
    afficher_consultations(consultations_test)

    # Test 4 : historique d'un patient existant
    print("[Test 4] Historique de Fatou Diallo (ID 1) :")
    consultations_par_patient(consultations_test, 1)

    # Test 5 : historique d'un patient sans consultation
    print("[Test 5] Historique de Aminata Sow (ID 3) :")
    consultations_par_patient(consultations_test, 3)

    # Test 6 : saisie interactive intégrale
    print("[Test 6] Enregistrement interactif :")
    enregistrer_consultation(consultations_test, patients_test)
    afficher_consultations(consultations_test)