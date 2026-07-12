from structures import creer_patient

# Liste locale au cas où on lance le fichier tout seul
liste_patients = []

def ajouter_patient(liste_de_patients):
    while True:
        nom = input("Nom complet : ").strip()
        if nom == "":
            print("Erreur : le nom ne peut pas être vide.")
        else:
            break

    while True:
        try:
            age = int(input("Âge : "))
            if age < 0:
                print("Erreur : l'âge ne peut pas être négatif.")
            else:
                break
        except ValueError:
            print("Erreur : veuillez entrer un nombre valide.")

    while True:
        sexe = input("Sexe (M/F) : ").upper().strip()
        if sexe in ["M", "F"]:
            break
        else:
            print("Erreur : le sexe doit être M ou F.")

    patient = creer_patient(nom, age, sexe)
    liste_de_patients.append(patient)
    print("Patient ajouté avec succès.\n")

def afficher_patients(liste_de_patients):
    if len(liste_de_patients) == 0:
        print("Aucun patient enregistré.")
        return
    print("\n================ LISTE DES PATIENTS ================")
    print(f"{'ID':<5} {'Nom':<25} {'Âge':<6} {'Sexe'}")
    print("-" * 50)
    for p in list(liste_de_patients):
        print(f"{p['id']:<5} {p['nom']:<25} {p['age']:<6} {p['sexe']}")
    print("====================================================")

def compter_patients(liste_de_patients):
    return len(liste_de_patients)

def rechercher_patient(liste_de_patients, nom):
    for patient in liste_de_patients:
        # On compare directement sans rien transformer. 
        # Python va exiger que les majuscules et minuscules correspondent exactement.
        if nom in patient["nom"]:
            return patient
    return "Patient non trouvé."


def menu_patients(liste_partagee):
    while True:
        print("\n========== GESTION DES PATIENTS ==========")
        print("1. Ajouter un patient")
        print("2. Afficher les patients")
        print("3. Compter les patients")
        print("4. Rechercher un patient")
        print("5. Retour au menu principal") # Changé pour être clair !

        choix = input("Votre choix : ").strip()

        if choix == "1":
            ajouter_patient(liste_partagee)
        elif choix == "2":
            afficher_patients(liste_partagee)
        elif choix == "3":
            print("Nombre total de patients :", compter_patients(liste_partagee))
        elif choix == "4":
            nom = input("Entrez le nom du patient : ").strip()
            resultat = rechercher_patient(liste_partagee, nom)
            if isinstance(resultat, dict):
                print("\n===== PATIENT TROUVÉ =====")
                print("ID   :", resultat["id"])
                print("Nom  :", resultat["nom"])
                print("Âge  :", resultat["age"])
                print("Sexe :", resultat["sexe"])
            else:
                print(resultat)
        elif choix == "5":
            break # On arrête la boucle pour retourner au main.py !
        else:
            print("Erreur : choisissez un numéro entre 1 et 5.")

if __name__ == "__main__":
    menu_patients(liste_patients)