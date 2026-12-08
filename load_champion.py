import mlflow
import mlflow.sklearn  # Pour recharger un modèle scikit-learn
import pandas as pd

# Même base que le TP3
mlflow.set_tracking_uri("sqlite:///mlflow.db")

# Charger le champion par son alias, sans connaître sa version ni son run
model = mlflow.sklearn.load_model("models:/churn-model@champion")
print("Modele charge :", type(model).__name__)
print("Variables attendues :", list(model.feature_names_in_))

# Nouveau client (abonnement Standard, déjà transformé en 0/1)
client = pd.DataFrame([{
	"age": 35,
	"salaire": 2500,
	"anciennete": 1,
	"consommation": 10,
	"abonnement_Premium": False,
	"abonnement_Standard": True,
}])

# Garder les colonnes connues du modèle, dans le bon ordre
client = client[list(model.feature_names_in_)]

# Prédire : 1 = le client part, 0 = il reste
print("Le client va-t-il partir ? ->", "OUI" if model.predict(client)[0] == 1 else "NON")
