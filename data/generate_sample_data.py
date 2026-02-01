import argparse, random
import pandas as pd
import numpy as np

def generate(rows=1000, start_ts='2025-01-01 00:00:00'):
    rng = pd.date_range(start=start_ts, periods=rows, freq='h')  # use 'h' to avoid FutureWarning
    appliances = ['AC','WASHING_MACHINE','FRIDGE','LIGHTS','TV','OVEN']
    records = []
    for ts in rng:
        tariff = 1.5 if 18 <= ts.hour <= 22 else 1.0
        temp = 20 + 10 * np.sin(2*np.pi*(ts.dayofyear/365)) + np.random.normal(0,2)
        occupancy = random.choices([0,1], weights=[0.2,0.8])[0]
        for app in appliances:
            base = {'AC':1200,'WASHING_MACHINE':500,'FRIDGE':150,'LIGHTS':60,'TV':100,'OVEN':1000}[app]
            used = random.random() < (0.3 if app in ['WASHING_MACHINE','OVEN'] else 0.7)
            power = base * (0.8 + 0.4 * np.random.rand()) if used else 0
            records.append({'timestamp': ts, 'appliance': app, 'power_watts': int(power), 'occupancy': occupancy, 'tariff': tariff, 'temp_c': round(temp,1)})
    df = pd.DataFrame(records)
    return df

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--output', default='data/sample_consumption.csv')
    p.add_argument('--rows', type=int, default=1000)
    p.add_argument('--start', default='2025-01-01 00:00:00')
    args = p.parse_args()
    df = generate(rows=args.rows, start_ts=args.start)
    df.to_csv(args.output, index=False)
    print('Wrote', args.output)
