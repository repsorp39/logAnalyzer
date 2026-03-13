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



