from rapport import generate_rapport

data = {
    "source": "/logs_test",
    "total_lignes": 100,
    "par_niveau": {
        "ERROR": 10,
        "WARN": 20,
        "INFO": 70
    },
    "top5_erreurs": [
        "Erreur connexion",
        "Timeout",
        "Accès refusé",
        "Fichier manquant",
        "Erreur inconnue"
    ],
    "fichiers_traites": [
        "app1.log",
        "app2.log"
    ]
}

generate_rapport(data)