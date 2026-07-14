# 🏥 SUNU SANTÉ

Application de gestion médicale en ligne de commande développée en Python. Elle permet d'enregistrer des patients, de gérer leurs consultations et de générer des statistiques sur la patientèle d'un centre de santé.

## 📋 Description du projet

**SUNU SANTÉ** est un système de gestion simple pensé pour un petit centre de santé. Il permet de :
- Enregistrer et consulter la liste des patients
- Enregistrer les consultations médicales et les relier à un patient existant
- Consulter l'historique des consultations d'un patient donné
- Générer des statistiques globales (tranche d'âge dominante, répartition par sexe, motifs de consultation les plus fréquents)
- Générer une fiche complète pour un patient

Les données sont désormais stockées **de façon persistante dans une base de données MySQL** : elles ne sont plus perdues à la fermeture du programme.

## 🗂️ Structure du projet

```
sunu-sante/
├── main.py             # Point d'entrée de l'application, gère le menu principal
├── db.py                # Connexion centralisée à MySQL
├── schema.sql            # Script SQL de création de la base et des tables
├── structures.py       # Documentation de la structure des données
├── patients.py         # Gestion des patients (ajout, affichage, recherche) — MySQL
├── consultations.py    # Gestion des consultations médicales — MySQL
├── statistiques.py     # Calcul et affichage des statistiques — MySQL
├── requirements.txt     # Dépendances Python
└── README.md           # Ce fichier
```

## 🐬 Configuration de MySQL (XAMPP / WAMP)

1. **Démarrez MySQL** dans le panneau de contrôle XAMPP (ou WAMP).
2. **Créez la base de données** en important `schema.sql` :
   - Via **phpMyAdmin** : onglet *Importer* → sélectionnez `schema.sql` → *Exécuter*.
   - Ou en ligne de commande :
     ```bash
     mysql -u root -p < schema.sql
     ```
     (laissez le mot de passe vide si c'est la configuration par défaut de XAMPP)
3. **Installez la dépendance Python** :
   ```bash
   pip install -r requirements.txt
   ```
4. **Vérifiez/adaptez les identifiants** dans `db.py` si votre configuration MySQL
   diffère des valeurs par défaut XAMPP (`host=localhost`, `user=root`, `password=""`) :
   ```python
   DB_CONFIG = {
       "host": "localhost",
       "port": 3306,
       "user": "root",
       "password": "",
       "database": "sunu_sante",
   }
   ```
5. **Testez la connexion** :
   ```bash
   python db.py
   ```
   Vous devriez voir `✅ Connexion à MySQL réussie.`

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

- **Python 3**
- **MySQL** (via XAMPP/WAMP en local) pour le stockage persistant
- `mysql-connector-python` pour la connexion à la base
- Module `datetime` pour l'horodatage des consultations

## 📌 Remarques

- Les identifiants (patients et consultations) sont désormais générés automatiquement par MySQL (colonnes `AUTO_INCREMENT`).
- Les données sont **persistantes** : elles sont conservées entre chaque lancement du programme, dans la base `sunu_sante`.
