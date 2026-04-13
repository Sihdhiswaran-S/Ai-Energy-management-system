import pandas as pd
import numpy as np

EMISSION_FACTOR = 0.82  # kg CO2 per kWh (example)


def validate_and_load(file_like):
    # Accept file-like object from Flask
    filename = getattr(file_like, 'filename', '')
    if filename.endswith('.csv'):
        df = pd.read_csv(file_like)
    elif filename.endswith('.json'):
        df = pd.read_json(file_like)
    else:
        raise ValueError('Unsupported file format')
    return df


def clean_and_engineer(df):
    df = df.copy()
    # Standard expectations: timestamp, energy_kwh
    if 'timestamp' not in df.columns or 'energy_kwh' not in df.columns:
        raise ValueError('Dataset must contain timestamp and energy_kwh columns')
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df = df.sort_values('timestamp').reset_index(drop=True)
    df['hour'] = df['timestamp'].dt.hour
    df['day_of_week'] = df['timestamp'].dt.weekday
    df['is_weekend'] = (df['day_of_week'] >= 5).astype(int)
    # Fill missing energy values
    df['energy_kwh'] = df['energy_kwh'].fillna(method='ffill').fillna(method='bfill')
    # Historical features
    df['prev_load'] = df['energy_kwh'].shift(1).fillna(method='bfill')
    df['rolling_mean_3'] = df['energy_kwh'].rolling(window=3, min_periods=1).mean()
    # Simulated tariff and occupancy
    df['tariff'] = df['hour'].apply(lambda h: 8 if 17 <= h <= 20 else (5 if 8 <= h <= 16 else 3))
    df['occupancy'] = df['hour'].apply(lambda h: 0.8 if 9 <= h <= 17 else 0.3)
    df = df.reset_index(drop=True)
    return df


def compute_co2_saving(kwh_saved):
    return kwh_saved * EMISSION_FACTOR
