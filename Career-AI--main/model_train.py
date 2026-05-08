"""
model_train.py - Train and save ML models for Career Guidance System
Uses: Label Encoding, Logistic Regression, Random Forest
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import pickle
import os

# ─────────────────────────────────────────
# 1. LOAD DATASET
# ─────────────────────────────────────────
def load_data(filepath="career_dataset.csv"):
    df = pd.read_csv(filepath)
    return df

# ─────────────────────────────────────────
# 2. LABEL ENCODING
# ─────────────────────────────────────────
def encode_data(df):
    le_dict = {}
    categorical_cols = ["interest", "strongest_subject", "coding_skill",
                        "communication_skill", "math_skill", "preferred_work", "career_label"]
    
    df_encoded = df.copy()
    for col in categorical_cols:
        le = LabelEncoder()
        df_encoded[col] = le.fit_transform(df[col])
        le_dict[col] = le  # save encoder for later use
    
    return df_encoded, le_dict

# ─────────────────────────────────────────
# 3. TRAIN MODELS
# ─────────────────────────────────────────
def train_models(df_encoded, le_dict):
    feature_cols = ["interest", "strongest_subject", "coding_skill",
                    "communication_skill", "math_skill", "experience_years", "preferred_work"]
    target_col = "career_label"
    
    X = df_encoded[feature_cols]
    y = df_encoded[target_col]
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Logistic Regression
    lr_model = LogisticRegression(max_iter=1000, random_state=42)
    lr_model.fit(X_train, y_train)
    lr_pred = lr_model.predict(X_test)
    lr_acc = accuracy_score(y_test, lr_pred)
    
    # Random Forest
    rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
    rf_model.fit(X_train, y_train)
    rf_pred = rf_model.predict(X_test)
    rf_acc = accuracy_score(y_test, rf_pred)
    
    results = {
        "lr_accuracy": round(lr_acc * 100, 2),
        "rf_accuracy": round(rf_acc * 100, 2),
        "lr_report": classification_report(y_test, lr_pred,
                        target_names=le_dict["career_label"].classes_, output_dict=True),
        "rf_report": classification_report(y_test, rf_pred,
                        target_names=le_dict["career_label"].classes_, output_dict=True),
        "X_test": X_test,
        "y_test": y_test,
        "lr_pred": lr_pred,
        "rf_pred": rf_pred,
    }
    
    print(f"✅ Logistic Regression Accuracy : {lr_acc*100:.2f}%")
    print(f"✅ Random Forest Accuracy       : {rf_acc*100:.2f}%")
    
    return lr_model, rf_model, results

# ─────────────────────────────────────────
# 4. SAVE MODELS & ENCODERS
# ─────────────────────────────────────────
def save_artifacts(lr_model, rf_model, le_dict):
    os.makedirs("models", exist_ok=True)
    with open("models/lr_model.pkl", "wb") as f:
        pickle.dump(lr_model, f)
    with open("models/rf_model.pkl", "wb") as f:
        pickle.dump(rf_model, f)
    with open("models/label_encoders.pkl", "wb") as f:
        pickle.dump(le_dict, f)
    print("✅ Models and encoders saved to /models/")

# ─────────────────────────────────────────
# 5. LOAD SAVED MODELS
# ─────────────────────────────────────────
def load_artifacts():
    with open("models/lr_model.pkl", "rb") as f:
        lr_model = pickle.load(f)
    with open("models/rf_model.pkl", "rb") as f:
        rf_model = pickle.load(f)
    with open("models/label_encoders.pkl", "rb") as f:
        le_dict = pickle.load(f)
    return lr_model, rf_model, le_dict

# ─────────────────────────────────────────
# 6. PREDICT CAREER
# ─────────────────────────────────────────
def predict_career(user_input: dict, model_choice="Random Forest"):
    lr_model, rf_model, le_dict = load_artifacts()
    
    model = rf_model if model_choice == "Random Forest" else lr_model
    
    # Encode user inputs
    encoded = []
    feature_order = ["interest", "strongest_subject", "coding_skill",
                     "communication_skill", "math_skill", "experience_years", "preferred_work"]
    
    for feature in feature_order:
        val = user_input[feature]
        if feature == "experience_years":
            encoded.append(int(val))
        else:
            le = le_dict[feature]
            encoded.append(le.transform([val])[0])
    
    X_pred = np.array(encoded).reshape(1, -1)
    pred_encoded = model.predict(X_pred)[0]
    career = le_dict["career_label"].inverse_transform([pred_encoded])[0]
    
    # Get probabilities for top 3
    proba = model.predict_proba(X_pred)[0]
    top3_idx = np.argsort(proba)[::-1][:3]
    top3 = [(le_dict["career_label"].inverse_transform([i])[0], round(proba[i]*100, 1))
            for i in top3_idx]
    
    return career, top3


if __name__ == "__main__":
    df = load_data()
    df_encoded, le_dict = encode_data(df)
    lr_model, rf_model, results = train_models(df_encoded, le_dict)
    save_artifacts(lr_model, rf_model, le_dict)
