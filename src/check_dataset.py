import pandas as pd

# Charger le dataset features quotidiennes
df = pd.read_parquet("data/processed/features_daily.parquet")

# Nombre de lignes
print("Nombre de lignes :", len(df))

# Statistiques descriptives
print(df.describe())
