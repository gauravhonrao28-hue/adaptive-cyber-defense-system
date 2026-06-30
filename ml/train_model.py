import pandas as pd
import joblib

from sklearn.ensemble import IsolationForest

data = pd.read_csv(
    "datasets/training.csv"
)

model = IsolationForest(

    contamination=0.02,

    random_state=42

)

model.fit(data)

joblib.dump(
    model,
    "ml/model.pkl"
)

print("Model Trained")