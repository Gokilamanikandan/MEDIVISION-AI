# ==========================================
# MediVision AI
# Train Disease Prediction Model
# ==========================================

import pandas as pd

from sklearn.feature_extraction.text import CountVectorizer

from sklearn.naive_bayes import MultinomialNB

from sklearn.pipeline import Pipeline

import joblib


# Load Dataset
data = pd.read_csv("disease_dataset.csv")

# Features
X = data["Symptom"]

# Labels
y = data["Disease"]

# Create ML Pipeline
model = Pipeline([

    ("vectorizer", CountVectorizer()),

    ("classifier", MultinomialNB())

])

# Train Model
model.fit(X, y)

# Save Model
joblib.dump(model, "models/disease_model.pkl")

print("===================================")
print("AI Model Trained Successfully")
print("Model Saved Successfully")
print("Location : models/disease_model.pkl")
print("===================================")