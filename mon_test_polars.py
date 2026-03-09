import polars as pl  # <--- VÉRIFIEZ BIEN CETTE LIGNE (doit être "polars")

# 1. Données
donnees_brutes = [
    {"client_id": 1, "nom": "Alice", "achat": 150.0, "ville": "Paris"},
    {"client_id": 2, "nom": "Bob", "achat": 0.0, "ville": "Lyon"},
    {"client_id": 3, "nom": "Charlie", "achat": 230.5, "ville": None},
    {"client_id": 4, "nom": "Diana", "achat": -50.0, "ville": "Paris"},
    {"client_id": 5, "nom": "Eve", "achat": 89.0, "ville": "Marseille"},
]

# 2. Création
df = pl.DataFrame(donnees_brutes)

# 3. Traitement
df_clean = (
    df
    .filter(pl.col("achat") >= 0)
    .with_columns([
        pl.col("ville").fill_null("Inconnue"),
        (pl.col("achat") * 1.20).alias("achat_ttc"),
        (pl.col("achat") * 0.10).alias("remise_10_pourcent") 
    ])
)

print(df_clean)