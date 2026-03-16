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
    # Étape 1 : Récupération des arguments via l'analyseur
    try:

        # Appel de la fonction pour parser les arguments
        # Ce module gère automatiquement l'affichage de l'aide en cas d'erreur basique
        args = analyser.parse_arguments()

    except Exception as e:

        # En cas d'erreur imprévue lors du parsing
        print(f"Erreur fatale lors de l'analyse des arguments : {e}")

        # Arrêt système avec le code d'erreur 1 conformément aux exigences
        sys.exit(1)
    
    if __name__ == "__main__":
        # Démarrage de l'orchestrateur
        main()