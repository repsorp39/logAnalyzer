#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Point d'entrée et Orchestration (main.py)

Ce script est le point d'entrée principal de l'application LogAnalyzer.
Il se charge d'orchestrer les différentes étapes du processus de façon séquentielle et propre.
"""

# Importation des modules système et des modules développés pour le projet
import sys
import os
import analyser
import rapport
import archiver

def main():
    """
    Foncion principale orchestrant l'exécution complète du pipeline d'analyse. 
    Il gère aussi les erreurs étapes avec des blocs try/except pour garantir la robustese
    """

    # Etape 1 : Récupération des arguments via l'analyseur
    try:

        # Appel de la fonction pour parser les arguments
        # Ce module gère automatiquement l'affichage de l'aide en cas d'erreur basique
        args = analyser.parse_arguments()

    except Exception as e:

        # En cas d'erreur imprévue lors du parsing
        print(f"Erreur fatale lors de l'analyse des arguments : {e}")

        # Arrêt système avec le code d'erreur 1 conformément aux exigences
        sys.exit(1)
    
    # Etape 2 : Construction des chemins de manière absolue
    try:
        # Récupération du chemin absolu du dossier contenant le script actuel (__file__)
        dossier_script = os.path.dirname(os.path.abspath(__file__))
        
        # Construction du chemin absolu vers le dossier source
        chemin_source = os.path.abspath(os.path.join(dossier_script, args.source))
        
        # Construction du chemin absolu vers la destination de l'archive
        chemin_dest = os.path.abspath(os.path.join(dossier_script, args.dest))

    except Exception as e:

        # Capture de toute anomalie liée à la manipulation des chemins
        print(f"Erreur fatale lors de la construction des chemins : {e}")
        sys.exit(1)

    # Etape 3 : Analyse des logs
    print(f"Début de l'analyse des logs dans le dossier : {chemin_source}")
    try:
        # Exécution du processus d'analyse en filtrant selon le niveau spécifié
        resultats_analyse = analyser.analyze_logs(chemin_source, args.niveau)
        
        # Vérification qu'au moins un fichier a pu être traité et analysé
        fichiers_traites = resultats_analyse.get('fichiers_traites')

        if not fichiers_traites:
            # S'il n'y a aucun fichier, on quitte le programme proprement mais sans erreur
            print("Aucune analyse réalisée : aucun fichier traité. Arrêt du processus.")
            sys.exit(0)

    except Exception as e:

        # Gestion d'un plantage survenant lors de la lecture ou de l'analyse
        print(f"Erreur fatale lors de l'analyse des logs : {e}")
        sys.exit(1)

    # Etape 4: Génération du rapport formaté en JSON
    print("Génération du rapport d'analyse en cours...")
    try:

        # Lancement de la sauvegarde des résultats dans le dossier 'rapports'
        rapport.gen_rapport(resultats_analyse)

    except Exception as e:

        # Interception d'un éventuel blocage lors de l'écriture sur le disque
        print(f"Erreur fatale lors de la création du rapport JSON : {e}")
        sys.exit(1)

    # Etape 5: Archivage des fichiers que nous venons tout de suite de traiter
    print("Compression et archivage des logs...")

    try:

        # Appel de l'archiveur avec la liste explicite des fichiers à compresser
        archiver.archiver(fichiers_traites, chemin_dest)

    except Exception as e:

        # Contrôle des problèmes de permission ou d'espace lors de la création du tar.gz
        print(f"Erreur fatale lors de l'archivage des logs : {e}")
        sys.exit(1)

    # Etape 6: Nettoyage des anciens rapports conformément à la politique de rétention
    print(f"Nettoyage des rapports archivés depuis plus de {args.retention} jours...")
    try:

        # La fonction va scruter et supprimer les JSON dont l'âge dépasse X jours
        archiver.cleanUp(args.retention)

    except Exception as e:

        # Traitement d'erreur au cas où l'on ne puisse pas supprimer les fichiers
        print(f"Erreur fatale lors du nettoyage des anciens rapports : {e}")
        sys.exit(1)

    # Fin du programme, toutes les étapes se sont déroulées correctement bien sûr. HE
    print("Le processus LogAnalyzer Pro est terminé avec succès.")

    if __name__ == "__main__":
        # Démarrage de l'orchestrateur
        main()

