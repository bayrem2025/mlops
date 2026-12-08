# Prédiction du churn

Petit projet d'apprentissage automatique autour de la prédiction du départ
de clients (« churn »). Il contient un notebook d'exploration et de
modélisation ainsi qu'un script qui génère un jeu de données synthétique.

> Les données générées sont fictives et la règle de churn est volontairement
> simplifiée. Ce projet est pédagogique et ne constitue pas un modèle métier
> prêt à l'emploi.

## Contenu

- `app.py` : API FastAPI qui charge le modèle champion enregistré dans MLflow.
- `generate_data.py` : génère 500 clients fictifs et enregistre les données
  dans `churn_data.csv`.
- `churn_model.ipynb` : notebook d'analyse et d'entraînement d'un modèle de
  classification Random Forest.
- `churn_data.csv` : fichier créé par le script de génération.
- `train_mlflow.py` : lance plusieurs essais et les trace dans MLflow.
- `train_autolog.py` : exemple d'entraînement avec l'autologging MLflow.
- `register_model.py` : sélectionne le meilleur run et définit l'alias `champion`.
- `load_champion.py` : charge le modèle champion depuis le Registry.
- `deplacer_alias.py` : déplace temporairement puis restaure l'alias `champion`.
- `model.pkl` : copie locale d'un modèle entraîné.
- `mlflow.db` : métadonnées locales des expériences MLflow.

## Installation

Depuis le dossier du projet, créez et activez un environnement virtuel
(PowerShell sous Windows) :

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Workflow complet

1. Générer les données :

```powershell
python generate_data.py
```

2. Comparer plusieurs modèles et enregistrer les résultats dans MLflow :

```powershell
python train_mlflow.py
```

3. Sélectionner le meilleur run et enregistrer l'alias `champion` :

```powershell
python register_model.py
```

4. Vérifier le chargement du modèle :

```powershell
python load_champion.py
```

L'interface MLflow peut être lancée depuis le dossier du projet :

```powershell
mlflow ui --backend-store-uri sqlite:///mlflow.db
```

Puis ouvrir `http://127.0.0.1:5000`.

## API de prédiction

Démarrer l'API :

```powershell
uvicorn app:app --reload
```

La documentation interactive est disponible sur
`http://127.0.0.1:8000/docs`.

Exemple de requête :

```json
{
  "age": 35,
  "salaire": 2500,
  "abonnement": "Standard",
  "anciennete": 1,
  "consommation": 10
}
```

Endpoint principal : `POST /predict`. Endpoint de surveillance :
`GET /health`.

## Générer les données

Exécutez le script depuis le dossier du projet :

```powershell
python generate_data.py
```

Le script crée `churn_data.csv`, affiche les cinq premières lignes et indique
le taux de churn. Le jeu de données contient les variables `age`, `salaire`,
`abonnement`, `anciennete` et `consommation`, ainsi que la cible `churn`.

Un client est marqué comme churn (`1`) si sa consommation est inférieure à 30
et son ancienneté inférieure à 2 ans ; sinon, la cible vaut `0`.

## Ouvrir le notebook

Après l'installation des dépendances et la génération des données, lancez :

```powershell
jupyter notebook
```

Dans l'interface Jupyter, ouvrez `churn_model.ipynb` et exécutez ses cellules
dans l'ordre.
