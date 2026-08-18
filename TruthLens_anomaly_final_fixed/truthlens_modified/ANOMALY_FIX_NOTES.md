# Anomaly detection fix

The original Isolation Forest on sparse TF-IDF features produced nearly identical decision scores for short inputs, so the UI often showed NORMAL / 0.00%.

This version keeps Isolation Forest as an independent supporting signal and combines it with the existing fake-news probability to create a hybrid content-anomaly risk score. The final UI still shows REAL/FAKE plus ANOMALY status and score.

The frontend API is configured for the local Flask server at http://127.0.0.1:10000.
