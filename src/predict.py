"""
Prediction helper: load model + scaler, predict a single patient's stage.
"""

import os
import sys
import numpy as np
import joblib
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.data_preprocessing import FEATURE_COLS

CLASS_NAMES  = ["CN", "MCI", "AD"]
CLASS_LABELS = {
    "CN":  "Cognitively Normal",
    "MCI": "Mild Cognitive Impairment",
    "AD":  "Alzheimer's Disease",
}


def load_artifacts():
    model  = joblib.load("models/best_model.pkl")
    scaler = joblib.load("models/scaler.pkl")
    return model, scaler


def predict_single(patient_dict: dict) -> dict:
    """
    patient_dict keys:
        Age, Gender (M/F), Education, SES, MMSE, CDR, eTIV, nWBV, ASF
    Returns:
        { "stage": str, "label": str, "confidence": float, "probabilities": dict }
    """
    model, scaler = load_artifacts()

    gender_enc = 1 if patient_dict["Gender"] == "M" else 0
    row = [
        patient_dict["Age"],
        gender_enc,
        patient_dict["Education"],
        patient_dict["SES"],
        patient_dict["MMSE"],
        patient_dict["CDR"],
        patient_dict["eTIV"],
        patient_dict["nWBV"],
        patient_dict["ASF"],
    ]
    X = scaler.transform(np.array(row).reshape(1, -1))
    pred_idx  = model.predict(X)[0]
    proba     = model.predict_proba(X)[0]

    stage = CLASS_NAMES[pred_idx]
    return {
        "stage":         stage,
        "label":         CLASS_LABELS[stage],
        "confidence":    float(proba[pred_idx]),
        "probabilities": {cn: float(p) for cn, p in zip(CLASS_NAMES, proba)},
    }


if __name__ == "__main__":
    sample = {
        "Age": 75, "Gender": "F", "Education": 14, "SES": 2,
        "MMSE": 23, "CDR": 0.5, "eTIV": 1430.0, "nWBV": 0.71, "ASF": 1.25
    }
    result = predict_single(sample)
    print(f"Predicted Stage : {result['stage']} – {result['label']}")
    print(f"Confidence      : {result['confidence']:.2%}")
    print(f"Probabilities   : {result['probabilities']}")
