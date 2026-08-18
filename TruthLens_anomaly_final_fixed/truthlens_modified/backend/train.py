import pandas as pd
import re
import pickle
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import IsolationForest

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)


print("======================================")
print("       FAKE NEWS DETECTION")
print("======================================")


# -------------------------------------------------
# 1. LOAD DATASET
# -------------------------------------------------

print("\nLoading datasets...")

true_news = pd.read_csv("True.csv")
fake_news = pd.read_csv("Fake.csv")

print("Real articles:", len(true_news))
print("Fake articles:", len(fake_news))


# -------------------------------------------------
# 2. ADD LABELS
# -------------------------------------------------

# 1 = REAL
# 0 = FAKE

true_news["label"] = 1
fake_news["label"] = 0


# -------------------------------------------------
# 3. CREATE HEADLINE DATA
# -------------------------------------------------

# We train on headlines separately.
# This helps the model learn short news headlines.

real_headlines = pd.DataFrame({
    "content": true_news["title"],
    "label": 1
})

fake_headlines = pd.DataFrame({
    "content": fake_news["title"],
    "label": 0
})


# -------------------------------------------------
# 4. CREATE ARTICLE DATA
# -------------------------------------------------

true_news["title"] = true_news["title"].fillna("")
true_news["text"] = true_news["text"].fillna("")

fake_news["title"] = fake_news["title"].fillna("")
fake_news["text"] = fake_news["text"].fillna("")


real_articles = pd.DataFrame({
    "content": true_news["title"] + " " + true_news["text"],
    "label": 1
})

fake_articles = pd.DataFrame({
    "content": fake_news["title"] + " " + fake_news["text"],
    "label": 0
})


# -------------------------------------------------
# 5. COMBINE HEADLINES + ARTICLES
# -------------------------------------------------

df = pd.concat(
    [
        real_headlines,
        fake_headlines,
        real_articles,
        fake_articles
    ],
    ignore_index=True
)


print("\nTotal training examples:", len(df))


# -------------------------------------------------
# 6. REMOVE EMPTY TEXT
# -------------------------------------------------

df["content"] = df["content"].fillna("")

df = df[
    df["content"].str.strip().str.len() > 0
]


# -------------------------------------------------
# 7. TEXT CLEANING
# -------------------------------------------------

def clean_text(text):

    text = str(text)

    # lowercase
    text = text.lower()

    # remove URLs
    text = re.sub(
        r"http\S+|www\S+",
        " ",
        text
    )

    # remove special characters
    text = re.sub(
        r"[^a-zA-Z\s]",
        " ",
        text
    )

    # remove extra spaces
    text = re.sub(
        r"\s+",
        " ",
        text
    )

    return text.strip()


print("\nCleaning text...")

df["content"] = df["content"].apply(
    clean_text
)


# -------------------------------------------------
# 8. INPUT / LABEL
# -------------------------------------------------

X = df["content"]
y = df["label"]


# -------------------------------------------------
# 9. TRAIN / TEST SPLIT
# -------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


print("Training examples:", len(X_train))
print("Testing examples:", len(X_test))


# -------------------------------------------------
# 10. TF-IDF
# -------------------------------------------------

print("\nCreating TF-IDF features...")

vectorizer = TfidfVectorizer(
    stop_words="english",
    max_features=15000,
    ngram_range=(1, 2),
    min_df=2
)


X_train_vectorized = vectorizer.fit_transform(
    X_train
)

X_test_vectorized = vectorizer.transform(
    X_test
)


print(
    "TF-IDF features:",
    X_train_vectorized.shape[1]
)


# -------------------------------------------------
# 11. TRAIN MODEL
# -------------------------------------------------

print("\nTraining Logistic Regression...")

model = LogisticRegression(
    max_iter=1000,
    random_state=42
)

model.fit(
    X_train_vectorized,
    y_train
)


# -------------------------------------------------
# 12. TRAIN ANOMALY DETECTION MODEL
# -------------------------------------------------

print("\nTraining Isolation Forest for anomaly detection...")

# The anomaly detector learns the overall distribution of news
# text features. It is separate from the REAL/FAKE classifier.
anomaly_model = IsolationForest(
    n_estimators=200,
    contamination=0.05,
    random_state=42,
    n_jobs=-1
)

anomaly_model.fit(X_train_vectorized)

# Save training decision scores so the API can convert a new
# decision score into an easy-to-read 0-100 anomaly score.
train_anomaly_scores = anomaly_model.decision_function(
    X_train_vectorized
)

anomaly_artifact = {
    "model": anomaly_model,
    "training_scores": np.sort(train_anomaly_scores),
}


# -------------------------------------------------
# 13. TEST MODEL
# -------------------------------------------------

print("\nTesting model...")

y_pred = model.predict(
    X_test_vectorized
)


# -------------------------------------------------
# 13. EVALUATION
# -------------------------------------------------

accuracy = accuracy_score(
    y_test,
    y_pred
)

precision = precision_score(
    y_test,
    y_pred
)

recall = recall_score(
    y_test,
    y_pred
)

f1 = f1_score(
    y_test,
    y_pred
)


print("\n======================================")
print("       MODEL PERFORMANCE")
print("======================================")

print(
    f"Accuracy  : {accuracy * 100:.2f}%"
)

print(
    f"Precision : {precision * 100:.2f}%"
)

print(
    f"Recall    : {recall * 100:.2f}%"
)

print(
    f"F1 Score  : {f1 * 100:.2f}%"
)


print("\nClassification Report:")

print(
    classification_report(
        y_test,
        y_pred,
        target_names=[
            "FAKE",
            "REAL"
        ]
    )
)


print("\nConfusion Matrix:")

print(
    confusion_matrix(
        y_test,
        y_pred
    )
)


# -------------------------------------------------
# 14. SAVE MODEL
# -------------------------------------------------

with open(
    "model.pkl",
    "wb"
) as file:

    pickle.dump(
        model,
        file
    )


# -------------------------------------------------
# 15. SAVE VECTORIZER
# -------------------------------------------------

with open(
    "vectorizer.pkl",
    "wb"
) as file:

    pickle.dump(
        vectorizer,
        file
    )


# -------------------------------------------------
# 16. SAVE ANOMALY MODEL
# -------------------------------------------------

with open(
    "anomaly_model.pkl",
    "wb"
) as file:

    pickle.dump(
        anomaly_artifact,
        file
    )


print("\n======================================")
print("New models saved successfully!")
print("model.pkl")
print("vectorizer.pkl")
print("anomaly_model.pkl")
print("======================================")