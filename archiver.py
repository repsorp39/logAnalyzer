#!/usr/bin/env python3 et l'encodage # -*- coding: utf-8 -*-
import tarfile
import shutil
from datetime import datetime
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent


def archiver(log_file_tab, destination):
    """
    Archive des fichiers logs dans une archive tar.gz
    
    Args:
        log_file_tab: liste des chemins de fichier de log
        destination: chemin destination pour l'archive 
    """
    archive_name = "backup_" + datetime.now().strftime("%Y-%m-%d")
    temp_archive = SCRIPT_DIR / f"{archive_name}.tar.gz"
   
    abs_destination = Path(destination).resolve() if Path(destination).is_absolute() else SCRIPT_DIR / destination
    abs_destination.mkdir(parents=True, exist_ok=True)
    
    with tarfile.open(temp_archive, "w:gz") as tar:
        for file in log_file_tab:
            abs_file = Path(file).resolve() if Path(file).is_absolute() else SCRIPT_DIR / file
            tar.add(abs_file, arcname=Path(file).name)
    
    final_path = abs_destination / f"{archive_name}.tar.gz"
    shutil.move(str(temp_archive), str(final_path))
    
    print(f"Archive déplacée vers: {final_path}")



from pathlib import Path
from os import path, unlink
from datetime import datetime

'''
Cette fonction supprime les rapports JSON vieux de plus de N jours
Args:
    N (int): l'âge des fichiers à supprimer exprimer en jours, défaut 30
'''
def cleanUp(N: int = 30):
    rapport_dir = path.join(Path(__file__).parent.resolve(), 'rapports')
    dir_content = Path(rapport_dir)
    
    for file in dir_content.rglob("*.json"):
        mtime = path.getmtime(file)
        created_at = datetime.fromtimestamp(mtime)
        age = (datetime.now() - created_at).days
        if N <= age:
            unlink(file)
            print(f'Fichier `{file}` supprimé')
    