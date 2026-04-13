# AI-Powered Energy Management System (Software-Only)

This repository contains a complete implementation (backend + frontend + training script) for a software-only AI energy management system using React (frontend) and Flask (backend). The system supports file upload (CSV/JSON), dataset preview, model prediction, rule-based optimization, simulated real-time analytics, and a dashboard.

## Quick start

### Backend
1. Create and activate a Python virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # macOS/Linux
   venv\Scripts\activate    # Windows
   ```

2. Install dependencies:

   ```bash
   pip install -r backend/requirements.txt
   ```
3. Train model (creates `backend/model.pkl`):

   ```bash
   python notebooks/train_model.py --data data/sample_building.csv
   ```
4. Run backend:

   ```bash
   cd backend
   python app.py
   ```

### Frontend

1. Install frontend dependencies:

   ```bash
   cd frontend
   npm install
   ```
2. Run frontend:

   ```bash
   npm start
   ```

Open [http://localhost:3000](http://localhost:3000) and upload a dataset (CSV/JSON) to begin.

---
