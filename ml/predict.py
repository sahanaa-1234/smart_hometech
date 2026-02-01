import joblib
import pandas as pd
import os
from datetime import datetime

MODEL_PATH = os.path.join(os.path.dirname(__file__), "energy_model.joblib")

def _load_model(path=MODEL_PATH):
    if not os.path.exists(path):
        raise FileNotFoundError(f"Model file not found: {path}")
    return joblib.load(path)

def predict_for_hour(hour, model_path=MODEL_PATH):
    model = _load_model(model_path)
    now = datetime.now()
    X = pd.DataFrame([{
        'hour': int(hour),
        'dayofweek': int(now.weekday()),
        'month': int(now.month)
    }])
    return model.predict(X)[0]

def predict_next_hour(model_path=MODEL_PATH):
    model = _load_model(model_path)
    now = datetime.now()
    next_hour = (now.hour + 1) % 24
    X = pd.DataFrame([{
        'hour': int(next_hour),
        'dayofweek': int(now.weekday()),
        'month': int(now.month)
    }])
    return model.predict(X)[0]

if __name__ == '__main__':
    print("Predict next hour:", predict_next_hour())
