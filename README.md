# LogAnalyzer Pro

## Description du projet

LogAnalyzer Pro est un outil CLI professionnel d'analyse et de gestion de fichiers logs applicatifs. Développé dans le cadre d'un projet DevOps, il permet d'automatiser la supervision des logs, la génération de rapports statistiques au format JSON, l'archivage des fichiers traités et le nettoyage automatique des anciens rapports.

L'outil est conçu pour être robuste, planifiable via Cron et utilisable en environnement de production sans intervention humaine.

## Objectif

Analyser automatiquement les fichiers de logs (.log), extraire des statistiques par niveau de criticité (ERROR, WARN, INFO), générer des rapports JSON horodatés, archiver les logs traités et maintenir une politique de rétention des rapports.

---

## Prérequis et Installation

### Prérequis
- **Python 3.x** (version 3.6 ou supérieure recommandée)
- **Système d'exploitation** : Linux
- **Aucune dépendance externe** : utilise uniquement la bibliothèque standard Python

### Installation
1. Cloner ou télécharger le projet dans un répertoire local
2. Vérifier que Python 3 est installé :
```bash
   python3 --version
```
3. Rendre le script principal exécutable :
```bash
   chmod +x main.py
```

---

## Utilisation

### Commande de base
```bash
./main.py --source ./logs_test --dest ./backups --niveau ERROR --retention 30
```

### Arguments disponibles

| Argument      | Description                                          | Obligatoire | Valeur par défaut |
|---------------|------------------------------------------------------|-------------|-------------------|
| `--source`    | Chemin vers le dossier contenant les fichiers .log  | Oui         | -                 |
| `--dest`      | Chemin vers le dossier de destination des backups   | Oui         | -                 |
| `--niveau`    | Niveau de filtrage : ERROR, WARN, INFO, ALL         | Non         | ALL               |
| `--retention` | Nombre de jours de rétention des rapports JSON      | Non         | 30                |

### Exemples d'utilisation

**Analyser tous les logs du dossier logs_test/ avec tous les niveaux :**
```bash
./main.py --source ./logs_test --dest ./backups
```

**Filtrer uniquement les erreurs critiques :**
```bash
python3 main.py --source ./logs_test --dest ./backups --niveau ERROR
```

**Analyser les logs avec une rétention de 7 jours :**
```bash
python3 main.py --source ./logs_test --dest ./backups --retention 7
```

---

## Architecture du Projet

### Structure des fichiers
```
loganalyzer/
├── main.py          # Point d'entrée principal et orchestration
├── analyser.py      # Module 1 : Ingestion et analyse des logs
├── rapport.py       # Module 2 : Génération du rapport JSON
├── archiver.py      # Module 3 : Archivage et nettoyage
├── logs_test/       # Fichiers de logs pour les tests
│   ├── app1.log
│   ├── app2.log
│   └── app3.log
├── rapports/        # Dossier généré automatiquement (rapports JSON)
├── backups/         # Dossier généré automatiquement (archives .tar.gz)
└── README.md        # Documentation technique
```

### Description des modules

#### Module 1 : `analyser.py`
**Responsabilité** : Ingestion et analyse des fichiers logs

**Fonctionnalités** :
- Scan du dossier source pour détecter tous les fichiers .log
- Lecture et filtrage des lignes selon le niveau de criticité
- Calcul des statistiques :
  - Nombre total de lignes analysées
  - Comptage par niveau (ERROR, WARN, INFO)
  - Top 5 des messages ERROR les plus fréquents
- Détection de l'OS et de l'utilisateur courant pour les métadonnées

**Bibliothèques utilisées** : `argparse`, `glob`, `os`, `platform`

#### Module 2 : `rapport.py`
**Responsabilité** : Génération du rapport JSON structuré

**Fonctionnalités** :
- Création d'un fichier JSON horodaté au format `rapport_YYYY-MM-DD.json`
- Structure du rapport conforme aux spécifications :
  - Métadonnées (date, utilisateur, OS, source)
  - Statistiques (total lignes, répartition par niveau, top 5 erreurs)
  - Liste des fichiers traités
- Utilisation de chemins absolus

**Bibliothèques utilisées** : `json`, `datetime`, `os`

#### Module 3 : `archiver.py`
**Responsabilité** : Archivage des logs et nettoyage des anciens rapports

**Fonctionnalités** :
- Création d'une archive compressée `backup_YYYY-MM-DD.tar.gz` contenant tous les fichiers .log traités
- Déplacement de l'archive vers le dossier de destination
- Suppression automatique des rapports JSON dépassant la politique de rétention (N jours)
- Vérification de l'espace disque disponible avant archivage

**Bibliothèques utilisées** : `tarfile`, `shutil`, `os`, `time`, `subprocess`

#### Module 4 : `main.py`
**Responsabilité** : Orchestration et point d'entrée principal

**Fonctionnalités** :
- Appel séquentiel des 3 modules dans l'ordre correct
- Gestion robuste des erreurs avec try/except
- Validation des arguments CLI
- Création automatique des dossiers nécessaires
- Journalisation des opérations

**Bibliothèques utilisées** : `sys`, `os`, `argparse`

---

## Planification avec Cron

### Ligne Cron pour exécution hebdomadaire

Pour exécuter LogAnalyzer Pro **tous les dimanches à 03h00** :
```bash
0 3 * * 0 /chemin/absolu/vers/loganalyzer/main.py --source /var/log/apps --dest /var/backups/logs --niveau ALL --retention 30 >> /var/log/loganalyzer.log 2>&1
```

### Explication de la ligne Cron

| Champ | Valeur | Signification                |
|-------|--------|------------------------------|
| 1     | `0`    | Minute : à la minute 0       |
| 2     | `3`    | Heure : à 3h du matin        |
| 3     | `*`    | Jour du mois : tous les jours|
| 4     | `*`    | Mois : tous les mois         |
| 5     | `0`    | Jour de la semaine : dimanche|

**Note** : 
- Les logs d'exécution sont redirigés vers `/var/log/loganalyzer.log`
- `2>&1` capture les erreurs et les sorties standard

### Installer la tâche Cron
```bash
crontab -e
# Ajouter la ligne ci-dessus, puis sauvegarder
```

### Vérifier les tâches Cron actives
```bash
crontab -l
```

---

## Données de Test

Le dossier `logs_test/` contient 3 fichiers de logs simulant des logs applicatifs réels :

- **app1.log** : Logs d'une application web (20+ lignes)
- **app2.log** : Logs d'un service backend (20+ lignes)
- **app3.log** : Logs d'un worker de traitement (20+ lignes)

---

## Répartition des Tâches

| Membre           | Responsabilité                                    |
|------------------|---------------------------------------------------|
| ISSOUMA Naffisath | Module 1 (analyser.py) + Tests                    |
| ODJO Immaculée | Module 2 (rapport.py) + Documentation             |
| KEKE Karmel | Module 3 (archiver.py)          |
| HOUESSOU Euloge | Module 4 (main.py) +              |
| AZA O. Prosper | Tests d'intégration + README  + Intégration Cron             |

---

## Auteurs

- AZA O. Prosper
- KEKE Karmel
- HOUESSOU Euloge
- ISSOUMA Naffisath
- ODJO Immaculée

**Groupe** : 1
**Année universitaire** : 2025-2026  
**Date de rendu** : 25 mars 2026
---