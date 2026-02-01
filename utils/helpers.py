import pandas as pd

def load_consumption(path):
    return pd.read_csv(path, parse_dates=['timestamp'])
