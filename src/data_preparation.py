import pandas as pd
from pathlib import Path

RAW_PATH = "data/raw/ventes_ecommerce.csv"
PROCESSED_PATH = "data/processed/features_daily.parquet"

def prepare_data():
    df = pd.read_csv(RAW_PATH)

    # Création colonne date artificielle
    df["date"] = pd.date_range("2024-01-01", periods=len(df), freq="H").date

    # Données quotidiennes
    daily = (
        df.groupby("date")
        .agg(
            ca_total=("Purchase Price", "sum"), nb_commandes=("Purchase Price", "count")
        )
        .reset_index()
    )

    # Label : CA du jour suivant
    daily["label"] = daily["ca_total"].shift(-1)

    # Supprimer dernière ligne sans label
    daily = daily.dropna()

    Path("data/processed").mkdir(parents=True, exist_ok=True)
    daily.to_parquet(PROCESSED_PATH)

    print("Features sauvegardées :", PROCESSED_PATH)


# --- fonction pour les tests ---
def transform_data(input_data: dict) -> dict:
    """
    Exemple minimal : remplace None par 0
    """
    return {k: (v if v is not None else 0) for k, v in input_data.items()}


if __name__ == "__main__":
    prepare_data()
