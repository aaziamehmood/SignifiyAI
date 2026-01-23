# backend/gesture_detection/train.py

import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import os 
os.makedirs("../models", exist_ok=True) 

# Load dataset
data = pd.read_csv("../dataset/gestures.csv")

# Features: hand_count + all landmarks (exactly as in CSV, except label)
X = data.drop("label", axis=1)
y = data["label"]

print("Columns used for training (in order):")
print(X.columns.tolist())
print("Number of features:", X.shape[1])

# Encode labels (e.g., Hello, Yes, No, ThankYou)
encoder = LabelEncoder()
y_encoded = encoder.fit_transform(y)

# Train-test split (stratify for balance)
X_train, X_test, y_train, y_test = train_test_split(
    X, y_encoded, test_size=0.2, random_state=42, stratify=y_encoded
)

# Train Logistic Regression model
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)
acc = accuracy_score(y_test, y_pred)
print(f"Model Accuracy: {acc*100:.2f}%")
print("Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))
print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# Save model & encoder
joblib.dump(model, "../models/gesture_model.pkl")
joblib.dump(encoder, "../models/label_encoder.pkl")
print("Model and label encoder saved successfully.")
