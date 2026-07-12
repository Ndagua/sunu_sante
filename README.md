# 🏥 SUNU SANTÉ

Application de gestion médicale en ligne de commande développée en Python. Elle permet d'enregistrer des patients, de gérer leurs consultations et de générer des statistiques sur la patientèle d'un centre de santé.

## 📋 Description du projet

**SUNU SANTÉ** est un système de gestion simple pensé pour un petit centre de santé. Il permet de :
- Enregistrer et consulter la liste des patients
- Enregistrer les consultations médicales et les relier à un patient existant
- Consulter l'historique des consultations d'un patient donné
- Générer des statistiques globales (tranche d'âge dominante, répartition par sexe, motifs de consultation les plus fréquents)
- Générer une fiche complète pour un patient

Toutes les données sont stockées **en mémoire vive** (aucune base de données ni fichier de sauvegarde) : elles sont donc réinitialisées à chaque lancement du programme.

## 🗂️ Structure du projet

```
sunu-sante/
├── main.py             # Point d'entrée de l'application, gère le menu principal
├── structures.py       # Modélisation des données (patients, consultations)
├── patients.py         # Gestion des patients (ajout, affichage, recherche)
├── consultations.py    # Gestion des consultations médicales
├── statistiques.py     # Calcul et affichage des statistiques
└── README.md           # Ce fichier
```

## 🧩 Description des modules

### `structures.py`
Contient les fonctions de création des structures de données de base :
- `creer_patient(nom, age, sexe)` : crée un dictionnaire représentant un patient, avec un identifiant unique généré automatiquement
- `creer_consultation(id_patient, motif, date)` : crée un dictionnaire représentant une consultation, reliée à un patient via son `id`

**Structure d'un patient :**
```python
{"id": 1, "nom": "Awa Diop", "age": 34, "sexe": "F"}
```

**Structure d'une consultation :**
```python
{"id_consultation": 1, "id_patient": 1, "motif": "Paludisme", "date": "2026-07-04 10:30:00"}
```

### `patients.py`
Gère tout ce qui concerne les patients :
- `ajouter_patient()` : saisie interactive d'un nouveau patient, avec validation des entrées (nom non vide, âge positif, sexe M/F)
- `afficher_patients()` : affiche la liste complète des patients sous forme de tableau
- `compter_patients()` : retourne le nombre total de patients enregistrés
- `rechercher_patient()` : recherche un patient par une partie de son nom
- `menu_patients()` : menu interactif regroupant toutes ces fonctionnalités

### `consultations.py`
Gère l'enregistrement et la consultation des visites médicales :
- `enregistrer_consultation()` : enregistre une nouvelle consultation pour un patient existant, avec horodatage automatique
- `afficher_consultations()` : affiche toutes les consultations enregistrées
- `consultations_par_patient()` : affiche l'historique des consultations d'un patient précis

### `statistiques.py`
Calcule des statistiques à partir des données patients et consultations :
- `tranche_age_dominante()` : détermine la tranche d'âge la plus représentée
- `repartition_par_sexe()` : calcule le pourcentage d'hommes et de femmes
- `motifs_les_plus_frequents()` : classe les motifs de consultation par fréquence
- `generer_fiche_patient()` : affiche une fiche complète pour un patient (infos + historique)
- `menu_statistiques()` : menu interactif regroupant ces fonctionnalités

### `main.py`
Point d'entrée de l'application. Centralise les listes de patients et de consultations en mémoire, et affiche le menu principal permettant de naviguer entre tous les modules.

## ▶️ Installation et utilisation

### Prérequis
- Python 3 installé sur la machine

### Lancer l'application

```bash
git clone https://github.com/Ndagua/sunu_sante.git
cd sunu_sante
python main.py
```

### Menu principal

```
1. Accéder au Menu Patients (Ajout, Recherche...)
2. Enregistrer une nouvelle consultation
3. Afficher toutes les consultations
4. Voir l'historique des consultations d'un patient
5. Accéder au Menu Statistiques (Tranches d'âge, Fiches...)
6. Quitter l'application
```

## 🧪 Tester un module individuellement

Chaque fichier peut être exécuté seul pour tester ses fonctionnalités avec des données fictives :

```bash
python structures.py
python consultations.py
python statistiques.py
```

## 👥 Équipe du projet

| Membre | Module en charge |
|---|---|
| Royale Pascale MOUNTOU-MOUKENTO | `structures.py` |
| Mohamadou Madicke Diaby | `patients.py` |
| Ibrahima Traore | `consultations.py` |
| Etiennette Baby  | `statistiques.py` |
| Babacar Seck | `main.py` |

## 🛠️ Technologies utilisées

- **Python 3** (aucune bibliothèque externe requise)
- Module `datetime` pour l'horodatage des consultations

## 📌 Remarques

- Les identifiants (patients et consultations) sont générés automatiquement et sont uniques sur toute la durée d'exécution du programme.
- Les données ne sont pas persistantes : elles sont perdues à la fermeture du programme.
