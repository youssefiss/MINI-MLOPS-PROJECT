import pandas as pd
import joblib
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

DATA_PATH = "data/processed/features_daily.parquet"
MODEL_PATH = "models/model_latest.pkl"

df = pd.read_parquet(DATA_PATH)

X = df[["ca_total", "nb_commandes"]]
y = df["label"]

train_size = int(len(df) * 0.8)
X_train, X_test = X.iloc[:train_size], X.iloc[train_size:]
y_train, y_test = y.iloc[:train_size], y.iloc[train_size:]

model = RandomForestRegressor(n_estimators=200, random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

print("MAE :", mean_absolute_error(y_test, y_pred))
print("RMSE :", mean_squared_error(y_test, y_pred, squared=False))
print("R2 :", r2_score(y_test, y_pred))

joblib.dump(model, MODEL_PATH)
print("📌 Modèle sauvegardé :", MODEL_PATH)
