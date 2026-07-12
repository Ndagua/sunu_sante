"""
Projet 7 : SUNU SANTE
Tâche 4 — Statistiques et affichage (Personne D - Corrigé pour compatibilité)

Ce fichier calcule les statistiques demandées dans le sujet
(obligatoires + bonus) à partir des données patients et consultations.

STRUCTURE DES DONNÉES (alignée sur structures.py et consultations.py) :
    patient      = {"id": 1, "nom": "Awa Diop", "age": 34, "sexe": "F"}
    consultation = {"id_consultation": 1, "id_patient": 1, "motif": "Paludisme", "date": "2026-07-04"}
"""

# ------------------------------------------------------------------
# 1. tranche_age_dominante
# ------------------------------------------------------------------

def _tranche_age(age):
    """Fonction interne : renvoie l'étiquette de tranche d'âge d'un âge donné."""
    if age <= 10:
        return "0-10 ans"
    elif age <= 20:
        return "11-20 ans"
    elif age <= 30:
        return "21-30 ans"
    elif age <= 40:
        return "31-40 ans"
    elif age <= 50:
        return "41-50 ans"
    elif age <= 60:
        return "51-60 ans"
    else:
        return "61 ans et plus"


def tranche_age_dominante(liste_patients):
    """Détermine la tranche d'âge la plus représentée parmi les patients."""
    if not liste_patients:
        return None, 0

    compteur = {}
    for patient in liste_patients:
        tranche = _tranche_age(patient["age"])
        compteur[tranche] = compteur.get(tranche, 0) + 1

    tranche_max = max(compteur, key=compteur.get)
    return tranche_max, compteur[tranche_max]


# ------------------------------------------------------------------
# 2. motifs_les_plus_frequents
# ------------------------------------------------------------------

def motifs_les_plus_frequents(liste_consultations):
    """Calcule la fréquence de chaque motif de consultation (trié décroissant)."""
    compteur = {}
    for consultation in liste_consultations:
        motif = consultation["motif"]
        compteur[motif] = compteur.get(motif, 0) + 1

    compteur_trie = dict(
        sorted(compteur.items(), key=lambda item: item[1], reverse=True)
    )
    return compteur_trie


# ------------------------------------------------------------------
# 3. repartition_par_sexe
# ------------------------------------------------------------------

def repartition_par_sexe(liste_patients):
    """Calcule le pourcentage d'hommes et de femmes parmi les patients."""
    total = len(liste_patients)
    if total == 0:
        return {"M": 0.0, "F": 0.0}

    nb_hommes = sum(1 for p in liste_patients if p["sexe"] == "M")
    nb_femmes = sum(1 for p in liste_patients if p["sexe"] == "F")

    pourcentage_hommes = round(nb_hommes / total * 100, 1)
    pourcentage_femmes = round(nb_femmes / total * 100, 1)

    return {"M": pourcentage_hommes, "F": pourcentage_femmes}


# ------------------------------------------------------------------
# 4. generer_fiche_patient (CORRIGÉ POUR COMPATIBILITÉ)
# ------------------------------------------------------------------

def generer_fiche_patient(patient, liste_consultations):
    """Affiche une fiche complète pour UN patient donné."""
    historique = [
        c for c in liste_consultations if c["id_patient"] == patient["id"]
    ]

    print("\n===== FICHE PATIENT =====")
    print(f"ID           : {patient['id']}")
    print(f"Nom complet  : {patient['nom']}")
    print(f"Âge          : {patient['age']} ans")
    print(f"Sexe         : {patient['sexe']}")
    print(f"Consultations ({len(historique)}) :")
    if historique:
        for c in historique:
            print(f"  - [{c['date']}] {c['motif']}")
    else:
        print("  (aucune)")
    print("==========================\n")


# ------------------------------------------------------------------
# 5. AFFICHAGE / MENU DE STATISTIQUES
# ------------------------------------------------------------------

def afficher_statistiques(liste_patients, liste_consultations):
    """Affiche toutes les statistiques obligatoires + bonus de façon lisible."""
    print("\n========== STATISTIQUES SUNU SANTE ==========")

    # --- Tranche d'âge dominante ---
    tranche, nb = tranche_age_dominante(liste_patients)
    if tranche is None:
        print("Tranche d'âge dominante : aucun patient enregistré")
    else:
        print(f"Tranche d'âge dominante : {tranche} ({nb} patient(s))")

    # --- Répartition par sexe ---
    repartition = repartition_par_sexe(liste_patients)
    print(f"Répartition par sexe    : Hommes {repartition['M']:.1f} % "
          f"| Femmes {repartition['F']:.1f} %")

    # --- Motifs les plus fréquents ---
    print("Motifs de consultation  :")
    motifs = motifs_les_plus_frequents(liste_consultations)
    if not motifs:
        print("    (aucune consultation enregistrée)")
    else:
        for motif, nombre in motifs.items():
            print(f"    - {motif.ljust(20)} : {nombre} consultation(s)")

    print("===============================================\n")


def menu_statistiques(liste_patients, liste_consultations):
    """Menu interactif pour tester les statistiques depuis main.py."""
    while True:
        print("\n----- Menu Statistiques -----")
        print("1. Voir toutes les statistiques")
        print("2. Générer la fiche d'un patient")
        print("0. Retour au menu principal") # Plus clair pour l'utilisateur
        choix = input("Votre choix : ").strip()

        if choix == "1":
            afficher_statistiques(liste_patients, liste_consultations)
        elif choix == "2":
            if not liste_patients:
                print("Aucun patient enregistré.")
                continue
            print("Patients disponibles :")
            for p in liste_patients:
                print(f"  {p['id']} - {p['nom']}")
            id_saisi = input("ID du patient : ").strip()
            if not id_saisi.isdigit():
                print("  -> ID invalide.")
                continue
            id_patient = int(id_saisi)
            patient_trouve = next(
                (p for p in liste_patients if p["id"] == id_patient), None
            )
            if patient_trouve is None:
                print("  -> Aucun patient avec cet ID.")
            else:
                generer_fiche_patient(patient_trouve, liste_consultations)
        elif choix == "0":
            break
        else:
            print("Choix invalide, réessayez.")


# ------------------------------------------------------------------
# 6. JEU DE DONNÉES FICTIF POUR TESTER CE FICHIER SEUL (CORRIGÉ)
# ------------------------------------------------------------------

if __name__ == "__main__":
    from structures import creer_patient, creer_consultation

    patients_test = [
        creer_patient("Awa Diop", 34, "F"),
        creer_patient("Moussa Fall", 8, "M"),
        creer_patient("Bineta Sarr", 45, "F"),
        creer_patient("Ibrahima Ndiaye", 29, "M"),
        creer_patient("Fatou Ba", 12, "F"),
    ]

    # Modification des appels pour correspondre aux fonctions réelles
    consultations_test = [
        creer_consultation(patients_test[0]["id"], "Paludisme", "2026-07-01"),
        creer_consultation(patients_test[1]["id"], "Fièvre", "2026-07-02"),
        creer_consultation(patients_test[2]["id"], "Paludisme", "2026-07-02"),
        creer_consultation(patients_test[3]["id"], "Consultation de routine", "2026-07-03"),
        creer_consultation(patients_test[0]["id"], "Toux", "2026-07-04"),
        creer_consultation(patients_test[4]["id"], "Fièvre", "2026-07-04"),
    ]

    print(">>> Test avec un jeu de données fictif <<<")
    afficher_statistiques(patients_test, consultations_test)
    generer_fiche_patient(patients_test[0], consultations_test)