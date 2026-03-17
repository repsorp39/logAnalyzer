#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import json
import datetime
import platform


def generate_rapport(data):
    """
    Génère un rapport JSON horodaté à partir des données d'analyse.

    :param data: dictionnaire contenant les statistiques et informations des logs
    :return: chemin du fichier généré
    """

    #  Vérification des données
    if not isinstance(data, dict):
        raise ValueError("Les données doivent être un dictionnaire")

    #  Date actuelle
    now = datetime.datetime.now()
    date_str = now.strftime("%Y-%m-%d %H:%M:%S")
    file_date = now.strftime("%Y-%m-%d")

    # Utilisateur courant
    utilisateur = os.environ.get("USERNAME") or os.environ.get("USER") or "inconnu"

    # Système d'exploitation
    os_name = platform.system()

    # Chemin absolu du fichier courant
    base_dir = os.path.dirname(os.path.abspath(__file__))

    # Dossier de sortie (conforme au sujet)
    output_dir = os.path.join(base_dir, "rapports")
    os.makedirs(output_dir, exist_ok=True)

    # Nom du fichier
    file_name = f"rapport_{file_date}.json"
    file_path = os.path.join(output_dir, file_name)

    # Structure JSON imposée
    rapport = {
        "metadata": {
            "date": date_str,
            "utilisateur": utilisateur,
            "os": os_name,
            "source": data.get("source", "")
        },
        "statistiques": {
            "total_lignes": data.get("total_lignes", 0),
            "par_niveau": data.get("par_niveau", {
                "ERROR": 0,
                "WARN": 0,
                "INFO": 0
            }),
            "top5_erreurs": data.get("top5_erreurs", [])
        },
        "fichiers_traites": data.get("fichiers_traites", [])
    }

    # Écriture du fichier JSON
    try:
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(rapport, f, indent=4, ensure_ascii=False)
    except Exception as e:
        raise RuntimeError(f"Erreur lors de la génération du rapport : {e}")

    print(f"Rapport généré : {file_path}")

    return file_path