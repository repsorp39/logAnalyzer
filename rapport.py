from pathlib import Path
from os import path
from datetime import datetime
import json

def gen_rapport(analyser_info):
    """
        Génère un rapport d'analyse au format JSON.

        Cette fonction convertit les données d'analyse fournies en une chaîne JSON 
        et les sauvegarde dans un fichier horodaté (format rapport_AAAA-MM-JJ.json) 
        situé dans le dossier 'rapports'.

        Args:
            analyser_info (dict): Un dictionnaire contenant les métadonnées et 
                les statistiques de l'analyse (OS, utilisateur, erreurs).

        Returns:
            None
    """
    
    SCRIPT_DIR = Path(__file__).resolve().parent
    
    rapport_file_name = "rapport_" + datetime.now().strftime("%Y-%m-%d") + ".json"
    rapport_content = json.dumps(analyser_info, indent=4)
    rapport_file_dest = path.join(SCRIPT_DIR, 'rapports', rapport_file_name)
  
    with open(rapport_file_dest, 'w+') as f:
        f.write(rapport_content)
    print(f"Fichier {rapport_file_name} créé à {rapport_file_dest}.")

    """
    SCRIPT_DIR = Path(__file__).resolve().parent
    
    rapport_file_name = "rapport_" + datetime.now().strftime("%Y-%m-%d") + ".json"
    # On utilise ensure_ascii=False pour conserver les caractères accentués (UTF-8)
    rapport_content = json.dumps(analyser_info, indent=4, ensure_ascii=False)
    rapport_file_dest = path.join(SCRIPT_DIR, 'rapports', rapport_file_name)
  
    # On précise l'encodage utf-8 pour l'écriture des caractères spéciaux
    with open(rapport_file_dest, 'w', encoding='utf-8') as f:
        f.write(rapport_content)
    print(f"Fichier {rapport_file_name} créé à {rapport_file_dest}.")
    """


