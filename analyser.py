#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Module 1 : Ingestion et Analyse (analyser.py)

Ce module est responsable de l'ingestion des fichiers logs, du filtrage selon
le niveau de criticité, et du calcul des statistiques nécessaires à la génération
du rapport. Il détecte également les métadonnées système (OS, Utilisateur).

"""

import argparse
import glob
import os
import platform
from collections import Counter
from typing import Dict, List, Any, Optional


def parse_arguments() -> argparse.Namespace:
    """
    Configure et parse les arguments en ligne de commande.

    Returns:
        argparse.Namespace: Objet contenant les arguments parsed (--source, --niveau).
    """
    parser = argparse.ArgumentParser(
        description="LogAnalyzer Pro - Module d'Ingestion et d'Analyse",
        formatter_class=argparse.RawTextHelpFormatter
    )
    
    parser.add_argument(
        '--source',
        type=str,
        required=True,
        help='Chemin vers le dossier contenant les fichiers logs (obligatoire).'
    )
    
    parser.add_argument(
        '--niveau',
        type=str,
        choices=['ERROR', 'WARN', 'INFO', 'ALL'],
        default='ALL',
        help='Niveau de filtrage parmi ERROR, WARN, INFO, ALL (défaut : ALL).'
    )
    
    return parser.parse_args()


def get_system_metadata() -> Dict[str, str]:
    """
    Récupère les métadonnées relatives au système d'exécution.

    Returns:
        dict: Dictionnaire contenant 'os' et 'utilisateur'.
    """
    # Détection du système d'exploitation
    os_name = platform.system()
    
    # Détection de l'utilisateur (compatible Windows et Unix)
    user = os.environ.get('USER') or os.environ.get('USERNAME') or 'Inconnu'
    
    return {
        'os': os_name,
        'utilisateur': user
    }


def parse_log_line(line: str) -> Optional[Dict[str, str]]:
    """
    Parse une ligne de log selon le format attendu : 
    YYYY-MM-DD HH:MM:SS NIVEAU Message

    Args:
        line (str): Une ligne brute du fichier log.

    Returns:
        dict or None: Dictionnaire avec clés 'niveau' et 'message', 
                      ou None si la ligne est invalide.
    """
    line = line.strip()
    if not line:
        return None
    
    # Le format est : Date(10) + Espace + Heure(8) + Espace + Niveau + Espace + Message
    # On split au maximum 3 fois pour isoler le message qui peut contenir des espaces
    parts = line.split(' ', 3)
    
    if len(parts) < 4:
        return None
    
    # parts[0] = Date, parts[1] = Heure, parts[2] = Niveau, parts[3] = Message
    niveau = parts[2]
    message = parts[3]
    
    # Vérification basique de la validité du niveau
    if niveau not in ['ERROR', 'WARN', 'INFO']:
        return None
        
    return {
        'niveau': niveau,
        'message': message
    }


def analyze_logs(source_dir: str, level_filter: str) -> Dict[str, Any]:
    """
    Scanne le dossier source, lit les fichiers .log, filtre les lignes 
    et calcule les statistiques.

    Args:
        source_dir (str): Chemin absolu vers le dossier de logs.
        level_filter (str): Niveau de filtrage (ERROR, WARN, INFO, ALL).

    Returns:
        dict: Structure de données contenant metadata, statistiques et liste des fichiers.
    
    Raises:
        FileNotFoundError: Si le dossier source n'existe pas.
        PermissionError: Si la lecture du dossier est interdite.
    """
    # Normalisation du chemin en absolu
    source_path = os.path.abspath(source_dir)
    
    if not os.path.isdir(source_path):
        raise FileNotFoundError(f"Le dossier source n'existe pas : {source_path}")
    
    # Construction du pattern glob pour les fichiers .log
    # Utilisation de os.path.join pour la compatibilité multi-OS
    log_pattern = os.path.join(source_path, '*.log')
    log_files = glob.glob(log_pattern)
    
    if not log_files:
        print(f"Avertissement : Aucun fichier .log trouvé dans {source_path}")
    
    # Initialisation des compteurs
    total_lines = 0
    level_counts = Counter({'ERROR': 0, 'WARN': 0, 'INFO': 0})
    error_messages = Counter()
    files_processed = []
    
    # Récupération des métadonnées système
    metadata = get_system_metadata()
    metadata['source'] = source_path
    
    # Parcours de chaque fichier log
    for log_file in log_files:
        try:
            # On s'assure d'utiliser le chemin absolu pour le fichier aussi
            abs_file_path = os.path.abspath(log_file)
            files_processed.append(abs_file_path)
            
            with open(abs_file_path, 'r', encoding='utf-8') as f:
                for line in f:
                    parsed = parse_log_line(line)
                    
                    if parsed is None:
                        continue
                    
                    # Application du filtre de niveau
                    if level_filter != 'ALL' and parsed['niveau'] != level_filter:
                        continue
                    
                    # Mise à jour des statistiques
                    total_lines += 1
                    level_counts[parsed['niveau']] += 1
                    
                    # Collecte des messages ERROR pour le Top 5
                    if parsed['niveau'] == 'ERROR':
                        error_messages[parsed['message']] += 1
                        
        except PermissionError:
            print(f"Erreur : Permission refusée pour lire le fichier {log_file}")
            continue
        except Exception as e:
            print(f"Erreur lors de la lecture de {log_file} : {e}")
            continue
    
    # Calcul du Top 5 des erreurs
    top5_errors = [msg for msg, count in error_messages.most_common(5)]
    
    # Construction du dictionnaire de résultats compatible avec le Module 2
    resultats = {
        'metadata': metadata,
        'statistiques': {
            'total_lignes': total_lines,
            'par_niveau': dict(level_counts),
            'top5_erreurs': top5_errors
        },
        'fichiers_traites': files_processed
    }
    
    return resultats


def main():
    """
    Point d'entrée principal pour l'exécution standalone du module 1.
    Gère les erreurs et affiche les résultats dans la console.
    """
    try:
        args = parse_arguments()
        
        # Lancement de l'analyse
        resultats = analyze_logs(args.source, args.niveau)
        
        # Affichage simplifié pour vérification (le JSON sera généré par le Module 2)
        print("--- Analyse Terminée ---")
        print(f"Système : {resultats['metadata']['os']}")
        print(f"Utilisateur : {resultats['metadata']['utilisateur']}")
        print(f"Fichiers traités : {len(resultats['fichiers_traites'])}")
        print(f"Lignes analysées (filtrées) : {resultats['statistiques']['total_lignes']}")
        print(f"Détail par niveau : {resultats['statistiques']['par_niveau']}")
        print(f"Top 5 Erreurs : {resultats['statistiques']['top5_erreurs']}")
        
    except FileNotFoundError as e:
        print(f"Erreur Fatale : {e}")
        exit(1)
    except Exception as e:
        print(f"Erreur Inattendue : {e}")
        exit(1)


if __name__ == "__main__":
    main()