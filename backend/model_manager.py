import joblib
import numpy as np

MODEL_PATH = 'backend/model.pkl'


def load_model(path=MODEL_PATH):
    model = joblib.load(path)
    return model


def predict(model, features_dict):
    # features_dict should match engineered features order
    order = ['hour','day_of_week','is_weekend','prev_load','rolling_mean_3']
    x = np.array([features_dict.get(k, 0) for k in order]).reshape(1, -1)
    pred = model.predict(x)[0]
    return float(pred)
