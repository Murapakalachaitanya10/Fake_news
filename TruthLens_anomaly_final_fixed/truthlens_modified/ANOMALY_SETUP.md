# TruthLens – Anomaly Detection Setup

The project keeps the existing REAL/FAKE classifier and adds an Isolation Forest anomaly detector.

## First-time setup

From the `backend` folder:

```bash
python train_anomaly.py
```

This creates:

```text
anomaly_model.pkl
```

The Flask API loads this file and returns:

- `prediction`: REAL / FAKE / UNCERTAIN
- `confidence`: classifier confidence
- `anomaly_status`: NORMAL / ANOMALOUS
- `anomaly_score`: 0–100

You do **not** need to retrain `model.pkl` just to add the anomaly section. If you later retrain `train.py`, it also contains anomaly-model training logic.

## Frontend changes

- Existing prediction UI is preserved.
- Reason text is removed from the prediction result.
- Character counter added: `current / 5000 characters`.
- New Anomaly Prediction card appears below the prediction card.
- Feedback submissions are stored in browser Local Storage under `truthlens-feedback` as an array, so multiple submissions are retained.

## View feedback in Chrome/Edge

1. Open the TruthLens website.
2. Press `F12`.
3. Open **Application**.
4. Open **Local Storage**.
5. Select the TruthLens frontend origin.
6. Find the key `truthlens-feedback`.

The stored value contains the submitted name, email, rating, category, feedback, and submission timestamp.
