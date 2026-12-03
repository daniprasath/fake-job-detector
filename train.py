import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix

df = pd.read_csv("data/clean_jobs.csv")
df["clean_text"] = df["clean_text"].fillna("")

X_train, X_test, y_train, y_test = train_test_split(
    df["clean_text"], df["fraudulent"],
    test_size=0.2, random_state=42, stratify=df["fraudulent"]
)

tfidf = TfidfVectorizer(max_features=20000, ngram_range=(1, 2), stop_words="english")
X_train_vec = tfidf.fit_transform(X_train)
X_test_vec = tfidf.transform(X_test)

model = LogisticRegression(max_iter=1000, class_weight="balanced")
model.fit(X_train_vec, y_train)

pred = model.predict(X_test_vec)
print(classification_report(y_test, pred, target_names=["Real", "Fake"]))
print(confusion_matrix(y_test, pred))

import os
os.makedirs("models", exist_ok=True)
joblib.dump(model, "models/model.pkl")
joblib.dump(tfidf, "models/tfidf.pkl")
print("Model saved")