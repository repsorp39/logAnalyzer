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
    