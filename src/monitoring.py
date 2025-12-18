import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

LOG_FILE = "data/predictions_log.csv"
REPORTS_DIR = Path("reports")
REPORTS_DIR.mkdir(exist_ok=True)

df = pd.read_csv(LOG_FILE, parse_dates=["datetime"])

# Série temporelle
plt.figure()
plt.plot(df["datetime"], df["prediction"])
plt.title("Evolution des prédictions")
plt.xlabel("Date")
plt.ylabel("Prédiction")
plt.savefig(REPORTS_DIR / "predictions_time_series.png")
plt.close()

# Histogramme
plt.figure()
plt.hist(df["prediction"], bins=20)
plt.title("Distribution des prédictions")
plt.xlabel("Valeur")
plt.ylabel("Fréquence")
plt.savefig(REPORTS_DIR / "predictions_histogram.png")
plt.close()

print("Rapports générés dans reports/")
