#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import tarfile
import shutil
from datetime import datetime
from pathlib import Path
from os import path, unlink
import platform
import subprocess


SCRIPT_DIR = Path(__file__).resolve().parent


def archiver(log_file_tab, destination):
    """
    Archive des fichiers logs dans une archive tar.gz
    
    Args:
        log_file_tab: liste des chemins de fichier de log
        destination: chemin destination pour l'archive 
    """
    try:
        archive_name = "backup_" + datetime.now().strftime("%Y-%m-%d")
        temp_archive = SCRIPT_DIR / f"{archive_name}.tar.gz"

        abs_destination = Path(destination).resolve() if Path(destination).is_absolute() else SCRIPT_DIR / destination
        abs_destination.mkdir(parents=True, exist_ok=True)
        
        # Vérifier l'espace disponible
        free_space = get_free_space(abs_destination)
        
        # Supposons qu'on ait un seuil de 1GB
        FREE_SPACE_THRESHOLD = 1 * 1024 * 1024
        
        if free_space <= FREE_SPACE_THRESHOLD:
            raise Exception("Espace disk insuffisant")
        
        with tarfile.open(temp_archive, "w:gz") as tar:
            for file in log_file_tab:
                abs_file = Path(file).resolve() if Path(file).is_absolute() else SCRIPT_DIR / file
                tar.add(abs_file, arcname=Path(file).name)
        
        final_path = abs_destination / f"{archive_name}.tar.gz"
        shutil.move(str(temp_archive), str(final_path))
        
        print(f"Archive déplacée vers: {final_path}")
        
        # remove already treated log file
        for f in log_file_tab:
            unlink(f)
                
    except PermissionError as e:
        print(f"Erreur : Permission refusée pour lire le fichier {e.filename} ")
    except Exception as e:
        print(f"Une erreur est survenue: {e}")

def cleanUp(N: int = 30):
    """
        Cette fonction supprime les rapports JSON vieux de plus de N jours
        Args:
            N (int): l'âge des fichiers à supprimer exprimer en jours, défaut 30
    """
    try:
        rapport_dir = path.join(SCRIPT_DIR, 'rapports')
        dir_content = Path(rapport_dir)
        
        for file in dir_content.rglob("*.json"):
            mtime = path.getmtime(file)
            
            # datetime.fromtimestamp convert timestamps to human readable date
            created_at = datetime.fromtimestamp(mtime)
            age = (datetime.now() - created_at).days
            if N <= age:
                try:
                    unlink(file)
                    print(f'Fichier `{file}` supprimé')
                except PermissionError as e:
                    print(f"Erreur : Permission refusée pour lire le fichier {e.filename} ")
    except Exception as e:
        print(f"Une erreur est survenue: {e}")
        
def get_free_space(path):
    """
        Cette fonction permet de récupérer l'espace disponible pour un chemin donné
        Args:
            path (str) : chemin du dossier dont on veut vérifier l'espace
    """

    os_name = platform.system()
    if(os_name == "Linux"):
        cmd = ["df", "-P", path]
        output = subprocess.check_output(cmd).decode("utf-8")
        lines = output.strip().split("\n")
        header, data = lines[0], lines[1]
        parts = data.split()
        available_kb = parts[3] 
        
        print(f"Available space on {path}: {available_kb} KB")
        return int(available_kb)  
            
    return None