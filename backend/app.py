from flask import Flask, request, jsonify
from flask_cors import CORS
import traceback

from preprocessing import validate_and_load, clean_and_engineer
from data_storage import store_dataframe, get_preview, get_next_window, reset_pointer
from model_manager import load_model, predict
from optimizer import optimize

app = Flask(__name__)
CORS(app)

# Load model at startup if exists
MODEL = None
try:
    MODEL = load_model()
    print('Model loaded at startup')
except Exception as e:
    print('Model not found at startup. Run training script to create backend/model.pkl')


@app.route('/upload', methods=['POST'])
def upload():
    try:
        if 'datafile' not in request.files:
            return jsonify({'message': 'No file uploaded'}), 400
        f = request.files['datafile']
        df = validate_and_load(f)
        df_proc = clean_and_engineer(df)
        store_dataframe(df_proc)
        reset_pointer()
        return jsonify({'message': 'File uploaded and processed', 'columns': list(df_proc.columns), 'rows': len(df_proc)})
    except Exception as e:
        traceback.print_exc()
        return jsonify({'message': str(e)}), 500


@app.route('/preview', methods=['GET'])
def preview():
    try:
        return jsonify(get_preview(10))
    except Exception as e:
        return jsonify([])


@app.route('/predict', methods=['POST'])
def api_predict():
    try:
        data = request.json or {}
        features = data.get('features')
        if MODEL is None:
            return jsonify({'error': 'Model not loaded'}), 500
        pred = predict(MODEL, features)
        return jsonify({'predicted_energy': pred})
    except Exception as e:
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500


@app.route('/simulate_step', methods=['GET'])
def simulate_step():
    # Returns next row features and prediction and optimization
    try:
        row = get_next_window()
        if row is None:
            return jsonify({'message': 'End of data'}), 200
        # Build feature dict
        features = {
            'hour': int(row['hour']),
            'day_of_week': int(row['day_of_week']),
            'is_weekend': int(row['is_weekend']),
            'prev_load': float(row['prev_load']),
            'rolling_mean_3': float(row['rolling_mean_3'])
        }
        if MODEL is None:
            return jsonify({'error': 'Model not loaded'}), 500
        pred = predict(MODEL, features)
        context = {
            'tariff': float(row.get('tariff', 5)),
            'baseline': float(row.get('energy_kwh', pred)),
            'non_essential_percent': 0.2
        }
        opt = optimize(pred, context)
        response = {'row': row, 'prediction': pred, 'optimization': opt}
        return jsonify(response)
    except Exception as e:
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500


@app.route('/optimize', methods=['POST'])
def api_optimize():
    try:
        data = request.json or {}
        predicted = data.get('predicted_energy')
        context = data.get('context', {})
        res = optimize(predicted, context)
        return jsonify(res)
    except Exception as e:
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500


@app.route('/metrics', methods=['GET'])
def metrics():
    # Placeholder: in full system compute from held-out results
    return jsonify({'mae': None, 'rmse': None, 'r2': None})


@app.route('/alerts', methods=['GET'])
def alerts():
    # Simple: return empty or compute from data
    return jsonify([])


if __name__ == '__main__':
    app.run(debug=True, port=5000)
