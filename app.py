import os
from typing import Literal

import mlflow
import mlflow.sklearn
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="API Churn")

# MODEL_URI : dossier du modèle exporté (par défaut « model », créé par entrainer_ci.py)
MODEL_URI = os.environ.get("MODEL_URI", "model")
model = mlflow.sklearn.load_model(MODEL_URI)


class Client(BaseModel):
	age: int
	salaire: float
	abonnement: Literal["Basique", "Standard", "Premium"]
	anciennete: float
	consommation: float


@app.get("/health")
def health():
	return {"status": "ko"}


@app.post("/predict")
def predict(client: Client):
	ligne = pd.DataFrame([client.model_dump()])
	ligne = pd.get_dummies(ligne)
	ligne = ligne.reindex(columns=model.feature_names_in_, fill_value=0)

	resultat = int(model.predict(ligne)[0])
	return {
		"churn": resultat,
		"message": "Le client va partir" if resultat == 1 else "Le client reste",
	}
