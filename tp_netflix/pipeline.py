# pipeline.py
import pandas as pd

# =========================
# Chargement des données
# =========================
try:
    df = pd.read_parquet("clients_nettoyes.parquet")
except FileNotFoundError:
    print("⚠️ Le fichier 'clients_nettoyes.parquet' est introuvable !")
    exit()

# Affichage des 5 premières lignes
print("=== 5 premières lignes ===")
print(df.head())

# Affichage de la dimension
print("\n=== Dimensions du DataFrame ===")
print(df.shape)

# Affichage des types de colonnes
print("\n=== Types de colonnes ===")
print(df.dtypes)

# Affichage des valeurs manquantes
print("\n=== Valeurs manquantes par colonne ===")
print(df.isna().sum())

# =========================
# Nettoyage des colonnes
# =========================

# Normaliser les noms de colonnes : minuscules et sans espaces
df.columns = [c.strip().lower() for c in df.columns]

# Remplir les valeurs manquantes
for col, default in [('director', 'Unknown'), ('cast', 'Not specified'), ('country', 'Unknown')]:
    if col in df.columns:
        df[col] = df[col].fillna(default)

# Remplir date_added et rating si elles existent
if 'date_added' in df.columns:
    df['date_added'] = df['date_added'].fillna("Unknown")
if 'rating' in df.columns:
    df['rating'] = df['rating'].fillna("Not rated")
if 'duration' in df.columns:
    df['duration'] = df['duration'].fillna("Unknown")

# =========================
# Catégorisation selon la durée
# =========================
def categorize_length(row):
    duration = str(row.get('duration', ''))
    # Séries
    if "Season" in duration or "Seasons" in duration:
        return "Series"
    # Films
    elif "min" in duration:
        try:
            minutes = int(duration.replace("min", "").strip())
            if minutes < 60:
                return "Short Film"
            elif minutes <= 120:
                return "Medium Film"
            else:
                return "Long Film"
        except ValueError:
            return "Unknown"
    else:
        return "Unknown"

if 'duration' in df.columns:
    df['content_length_category'] = df.apply(categorize_length, axis=1)

# =========================
# Vérification finale
# =========================
print("\n=== Exemple de DataFrame après traitement ===")
print(df.head())

print("\n=== Catégories de contenu ===")
if 'content_length_category' in df.columns:
    print(df['content_length_category'].value_counts())

# =========================
# Sauvegarde du DataFrame nettoyé
# =========================
df.to_parquet("clients_nettoyes_pipeline.parquet", index=False)
print("\n✅ Pipeline terminé. Fichier sauvegardé : 'clients_nettoyes_pipeline.parquet'")