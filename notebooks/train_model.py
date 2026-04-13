# Simple script to train baseline LinearRegression and RandomForest and save the best model as model.pkl
import argparse
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib


def feature_engineer(df):
    df = df.copy()
    # Expect timestamp column named 'timestamp' and target 'energy_kwh'
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df = df.sort_values('timestamp')
    df['hour'] = df['timestamp'].dt.hour
    df['day_of_week'] = df['timestamp'].dt.weekday
    df['is_weekend'] = df['day_of_week'] >= 5
    df['prev_load'] = df['energy_kwh'].shift(1).fillna(method='bfill')
    df['rolling_mean_3'] = df['energy_kwh'].rolling(window=3, min_periods=1).mean()
    df = df.dropna()
    return df


def train(args):
    df = pd.read_csv(args.data)
    df = feature_engineer(df)
    features = ['hour','day_of_week','is_weekend','prev_load','rolling_mean_3']
    X = df[features]
    y = df['energy_kwh']
    # Chronological split
    split = int(len(df)*0.8)
    X_train, X_test = X.iloc[:split], X.iloc[split:]
    y_train, y_test = y.iloc[:split], y.iloc[split:]

    # Baseline
    lr = LinearRegression()
    lr.fit(X_train, y_train)
    lr_pred = lr.predict(X_test)

    # Random Forest
    rf = RandomForestRegressor(n_estimators=100, random_state=42)
    rf.fit(X_train, y_train)
    rf_pred = rf.predict(X_test)

    # Evaluate
    def metrics(y_true, y_pred):
        mae = mean_absolute_error(y_true, y_pred)
        rmse = mean_squared_error(y_true, y_pred, squared=False)
        r2 = r2_score(y_true, y_pred)
        return mae, rmse, r2

    lr_metrics = metrics(y_test, lr_pred)
    rf_metrics = metrics(y_test, rf_pred)

    print('LinearRegression MAE RMSE R2', lr_metrics)
    print('RandomForest MAE RMSE R2', rf_metrics)

    # Choose RF if better RMSE
    chosen = rf if rf_metrics[1] <= lr_metrics[1] else lr
    joblib.dump(chosen, 'backend/model.pkl')
    print('Saved model to backend/model.pkl')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--data', required=True, help='Path to CSV data with timestamp and energy_kwh')
    args = parser.parse_args()
    train(args)
