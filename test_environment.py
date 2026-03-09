import pandas as pd # 'pd' = alias conventionnel pour pandas
import mon_test_polars as pl # 'pl' = alias pour polars
import sys # Module système de Python (infos sur l'environnement)
# LIGNE 5 : Vérification des versions (évite les bugs de compatibilité)
print("=" * 50) # Affiche 50 fois le caractère "=" (séparateur visuel)
print("VÉRIFICATION DE L'ENVIRONNEMENT")
print("=" * 50)
# LIGNE 10 : f-string = formatage de texte moderne en Python
# {sys.version} = insère la version de Python automatiquement
print(f"Python version : {sys.version}")
# LIGNE 13 : Vérification que pandas est bien installé
# pd.__version__ = attribut interne de pandas contenant sa version
print(f"Pandas version : {pd.__version__}")
# LIGNE 16 : Vérification polars
print(f"Polars version : {pl.__version__}")
# LIGNE 19 : Message de succès
print("\n Environnement prêt ! Vous pouvez commencer le cours.")