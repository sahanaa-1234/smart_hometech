"""Train baseline RandomForestRegressor to predict hourly household consumption.
Compatible with old and new scikit-learn versions (handles RMSE calculation robustly).
"""
import argparse
import pandas as pd
import joblib
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error

def prepare(df):
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    agg = df.groupby('timestamp').power_watts.sum().reset_index()
    agg['hour'] = agg['timestamp'].dt.hour
    agg['dayofweek'] = agg['timestamp'].dt.dayofweek
    agg['month'] = agg['timestamp'].dt.month
    X = agg[['hour','dayofweek','month']]
    y = agg['power_watts']
    return X, y

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--input', default='data/sample_consumption.csv')
    p.add_argument('--model', default='ml/energy_model.joblib')
    args = p.parse_args()

    df = pd.read_csv(args.input)
    X, y = prepare(df)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    preds = model.predict(X_test)

    # robust RMSE calculation
    try:
        rmse = mean_squared_error(y_test, preds, squared=False)
    except TypeError:
        rmse = np.sqrt(mean_squared_error(y_test, preds))

    print('RMSE:', rmse)
    joblib.dump(model, args.model)
    print('Saved model to', args.model)
