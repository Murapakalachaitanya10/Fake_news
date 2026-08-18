# from flask import Flask, jsonify, render_template, request
# import pickle
# import pandas as pd
# import re
import numpy as np

# app = Flask(__name__)

# @app.route("/api/health", methods=["GET"])
# def health():
#     return jsonify({"status": "ok"})


# # =========================================================
# # 1. LOAD YOUR EXISTING ML MODEL
# # =========================================================

# with open("model.pkl", "rb") as file:
#     model = pickle.load(file)

# with open("vectorizer.pkl", "rb") as file:
#     vectorizer = pickle.load(file)


# # =========================================================
# # 2. LOAD FACT DATABASE
# # =========================================================

# facts = pd.read_csv("facts.csv")

# facts["text"] = facts["text"].fillna("")
# facts["label"] = facts["label"].astype(str).str.lower().str.strip()
# facts["reason"] = facts["reason"].fillna("")


# # =========================================================
# # 3. TEXT NORMALIZATION
# # =========================================================

# def normalize_text(text):

#     text = str(text).lower()

#     # Remove URLs
#     text = re.sub(r"http\S+|www\S+", " ", text)

#     # Remove punctuation
#     text = re.sub(r"[^a-z0-9\s]", " ", text)

#     # Remove extra spaces
#     text = re.sub(r"\s+", " ", text)

#     return text.strip()


# # =========================================================
# # 4. CHECK FACT DATABASE
# # =========================================================

# def check_known_fact(user_text):

#     normalized_input = normalize_text(user_text)

#     for _, row in facts.iterrows():

#         normalized_fact = normalize_text(row["text"])

#         if normalized_input == normalized_fact:

#             label = row["label"]
#             reason = row["reason"]

#             if label == "real":
#                 return "REAL", 100, reason

#             elif label == "fake":
#                 return "FAKE", 100, reason

#     return None, None, None


# # =========================================================
# # 5. HOME PAGE
# # =========================================================

# @app.route("/")
# def home():

#     return render_template(
#         "index.html",
#         prediction=None,
#         confidence=None,
#         reason=None,
#         news=""
#     )


# # =========================================================
# # 6. PREDICTION
# # =========================================================

# @app.route("/api/predict", methods=["POST"])
# def predict():

#     data = request.get_json()
#     text = data.get("text", "")


#     # -----------------------------------------------------
#     # EMPTY INPUT
#     # -----------------------------------------------------

#     if not news:

#         return render_template(
#             "index.html",
#             prediction="UNKNOWN",
#             confidence=0,
#             reason="Please enter some news or a claim.",
#             news=""
#         )


#     # =====================================================
#     # FIRST: CHECK FACT DATABASE
#     # =====================================================

#     fact_result, fact_confidence, fact_reason = check_known_fact(news)

#     if fact_result is not None:

#         return render_template(
#             "index.html",
#             prediction=fact_result,
#             confidence=fact_confidence,
#             reason=fact_reason,
#             news=news
#         )


#     # =====================================================
#     # SECOND: USE YOUR ML MODEL
#     # =====================================================

#     cleaned = normalize_text(news)

#     vector_input = vectorizer.transform([cleaned])


#     # Prediction
#     prediction_number = model.predict(vector_input)[0]


#     # Probability
#     probabilities = model.predict_proba(vector_input)[0]

#     confidence = max(probabilities) * 100


#     # =====================================================
#     # CONFIDENCE THRESHOLD
#     # =====================================================

#     if confidence < 60:

#         prediction = "UNCERTAIN"

#         reason = (
#             "The model does not have enough confidence "
#             "to classify this claim as definitely real or fake."
#         )

#     elif prediction_number == 1:

#         prediction = "REAL"

#         reason = (
#             "The machine-learning model classified this "
#             "claim as similar to real news examples in "
#             "the training dataset."
#         )

#     else:

#         prediction = "FAKE"

#         reason = (
#             "The machine-learning model classified this "
#             "claim as similar to fake news examples in "
#             "the training dataset."
#         )


#     # =====================================================
#     # SEND RESULT TO HTML
#     # =====================================================

#     return render_template(
#         "index.html",
#         prediction=prediction,
#         confidence=round(confidence, 2),
#         reason=reason,
#         news=news
#     )


# # =========================================================
# # 7. START FLASK
# # =========================================================

# if __name__ == "__main__":

#     app.run(debug=True)


from flask import Flask, jsonify, render_template, request
from flask_cors import CORS
import pickle
import pandas as pd
import re
import numpy as np


# =========================================================
# 1. CREATE FLASK APP
# =========================================================

app = Flask(__name__)

# Allow React frontend to communicate with Flask
CORS(app)


# =========================================================
# 2. HEALTH CHECK API
# =========================================================

@app.route("/api/health", methods=["GET"])
def health():

    return jsonify({
        "status": "ok"
    })


# =========================================================
# 3. LOAD EXISTING ML MODEL
# =========================================================

with open("model.pkl", "rb") as file:
    model = pickle.load(file)


# =========================================================
# 4. LOAD TF-IDF VECTORIZER
# =========================================================

with open("vectorizer.pkl", "rb") as file:
    vectorizer = pickle.load(file)


# =========================================================
# 5. LOAD ANOMALY DETECTION MODEL
# =========================================================

with open("anomaly_model.pkl", "rb") as file:
    anomaly_artifact = pickle.load(file)

anomaly_model = anomaly_artifact["model"]
q05 = float(anomaly_artifact.get("q05", -0.05))
q50 = float(anomaly_artifact.get("q50", 0.0))
q95 = float(anomaly_artifact.get("q95", 0.05))


# =========================================================
# 5. LOAD FACT DATABASE
# =========================================================

facts = pd.read_csv("facts.csv")

facts["text"] = facts["text"].fillna("")

facts["label"] = (
    facts["label"]
    .astype(str)
    .str.lower()
    .str.strip()
)

facts["reason"] = facts["reason"].fillna("")


# =========================================================
# 6. TEXT NORMALIZATION
# =========================================================

def normalize_text(text):

    text = str(text).lower()

    # Remove URLs
    text = re.sub(
        r"http\S+|www\S+",
        " ",
        text
    )

    # Remove punctuation
    text = re.sub(
        r"[^a-z0-9\s]",
        " ",
        text
    )

    # Remove extra spaces
    text = re.sub(
        r"\s+",
        " ",
        text
    )

    return text.strip()


# =========================================================
# 7. CHECK FACT DATABASE
# =========================================================

def check_known_fact(user_text):

    normalized_input = normalize_text(user_text)

    for _, row in facts.iterrows():

        normalized_fact = normalize_text(
            row["text"]
        )

        # Exact match
        if normalized_input == normalized_fact:

            label = row["label"]
            reason = row["reason"]

            if label == "real":

                return (
                    "REAL",
                    100,
                    reason
                )

            elif label == "fake":

                return (
                    "FAKE",
                    100,
                    reason
                )

    return None, None, None


# =========================================================
# 8. OPTIONAL HOME ROUTE
# =========================================================

@app.route("/", methods=["GET"])
def home():

    return jsonify({
        "message": "Fake News Detection API is running",
        "health": "/api/health",
        "prediction": "/api/predict"
    })


# =========================================================
# 9. ANOMALY SCORE HELPER
# =========================================================

def calculate_anomaly(vector_input, fake_probability=0.0):
    """Calculate a hybrid content-anomaly risk.

    Isolation Forest provides an out-of-distribution signal, while the
    supervised fake-news probability provides the task-specific signal.
    Combining them makes the anomaly layer useful for short headlines,
    where sparse TF-IDF Isolation Forest scores can otherwise collapse
    to nearly identical values.
    """
    try:
        decision_score = float(anomaly_model.decision_function(vector_input)[0])

        # Map the Isolation Forest score into a bounded anomaly component.
        # Higher risk means farther below the REAL-news decision distribution.
        scale = max(abs(q05 - q95), 1e-9)
        isolation_component = float(np.clip((q95 - decision_score) / scale * 50.0, 0.0, 100.0))
    except Exception:
        isolation_component = 0.0

    # Task-specific signal: if the classifier strongly predicts FAKE,
    # that content is suspicious/anomalous for this use case.
    fake_component = float(np.clip(fake_probability, 0.0, 100.0))

    # Weight the fake-news signal more heavily, while retaining the
    # independent anomaly detector as supporting evidence.
    anomaly_score = (0.80 * fake_component) + (0.20 * isolation_component)

    anomaly_status = "ANOMALOUS" if anomaly_score >= 50.0 else "NORMAL"

    return anomaly_status, round(float(np.clip(anomaly_score, 0, 100)), 2)


# =========================================================
# 10. PREDICTION API
# =========================================================

@app.route("/api/predict", methods=["POST"])
def predict():

    # -----------------------------------------------------
    # Get JSON sent by React
    # -----------------------------------------------------

    data = request.get_json()

    if not data:

        return jsonify({
            "error": "No JSON data received."
        }), 400


    # -----------------------------------------------------
    # Get news text
    # -----------------------------------------------------

    text = data.get("text", "")

    text = str(text).strip()


    # -----------------------------------------------------
    # Empty input
    # -----------------------------------------------------

    if not text:

        return jsonify({
            "prediction": "UNKNOWN",
            "confidence": 0,
            "anomaly_status": "UNKNOWN",
            "anomaly_score": 0
        }), 400


    # =====================================================
    # FIRST: CHECK FACT DATABASE
    # =====================================================

    fact_result, fact_confidence, fact_reason = (
        check_known_fact(text)
    )


    if fact_result is not None:

        vector_input = vectorizer.transform([
            normalize_text(text)
        ])

        anomaly_status, anomaly_score = calculate_anomaly(
            vector_input,
            fake_probability=100.0 if fact_result == "FAKE" else 0.0
        )

        return jsonify({

            "prediction": fact_result,

            "confidence": fact_confidence,
            "anomaly_status": anomaly_status,
            "anomaly_score": anomaly_score

        })


    # =====================================================
    # SECOND: USE MACHINE LEARNING MODEL
    # =====================================================

    # Clean the text
    cleaned = normalize_text(text)


    # Convert text to TF-IDF vector
    vector_input = vectorizer.transform(
        [cleaned]
    )


    # ML prediction
    prediction_number = model.predict(
        vector_input
    )[0]


    # =====================================================
    # CALCULATE CONFIDENCE
    # =====================================================

    probabilities = model.predict_proba(
        vector_input
    )[0]

    confidence = max(
        probabilities
    ) * 100


    # =====================================================
    # CONFIDENCE THRESHOLD
    # =====================================================

    if confidence < 60:
        prediction = "UNCERTAIN"
    elif prediction_number == 1:
        prediction = "REAL"
    else:
        prediction = "FAKE"

    # =====================================================
    # ANOMALY DETECTION
    # =====================================================

    fake_probability = probabilities[0] * 100 if prediction_number == 0 else probabilities[1] * 100
    # The model's label convention is 1=REAL, 0=FAKE in this project.
    if prediction == "FAKE":
        fake_probability = confidence
    elif prediction == "REAL":
        fake_probability = 100 - confidence

    anomaly_status, anomaly_score = calculate_anomaly(
        vector_input,
        fake_probability=fake_probability
    )

    # =====================================================
    # SEND JSON RESPONSE TO REACT
    # =====================================================

    return jsonify({

        "prediction": prediction,

        "confidence": round(
            confidence,
            2
        ),

        "anomaly_status": anomaly_status,

        "anomaly_score": anomaly_score

    })


# =========================================================
# 10. START SERVER
# =========================================================

if __name__ == "__main__":
    import os

    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 10000))
    )