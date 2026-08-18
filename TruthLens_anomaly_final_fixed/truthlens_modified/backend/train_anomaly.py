import pickle
import re
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest

print("======================================")
print("   ANOMALY DETECTION TRAINING")
print("======================================")

with open("vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

# IMPORTANT: learn NORMAL patterns from REAL news only.
# Fake news is then treated as potentially anomalous.
true_news = pd.read_csv("True.csv")
true_news["title"] = true_news["title"].fillna("")
true_news["text"] = true_news["text"].fillna("")
texts = (true_news["title"] + " " + true_news["text"]).astype(str)

def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"http\\S+|www\\S+", " ", text)
    text = re.sub(r"[^a-zA-Z\\s]", " ", text)
    text = re.sub(r"\\s+", " ", text)
    return text.strip()

texts = texts.apply(clean_text)
texts = texts[texts.str.len() > 0]
texts = texts.sample(min(20000, len(texts)), random_state=42)

print(f"Training on {len(texts)} REAL-news examples...")
X = vectorizer.transform(texts)

model = IsolationForest(
    n_estimators=200,
    max_samples="auto",
    contamination=0.05,
    random_state=42,
    n_jobs=-1,
)
model.fit(X)

train_decision = model.decision_function(X)
q05, q50, q95 = np.percentile(train_decision, [5, 50, 95])

artifact = {
    "model": model,
    "q05": float(q05),
    "q50": float(q50),
    "q95": float(q95),
}

with open("anomaly_model.pkl", "wb") as f:
    pickle.dump(artifact, f)

print(f"5th percentile: {q05:.6f}")
print(f"Median:          {q50:.6f}")
print(f"95th percentile: {q95:.6f}")
print("Saved anomaly_model.pkl")
print("======================================")
