"""
Data preprocessing: loading, cleaning, encoding, scaling, splitting.
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
import joblib
import os

FEATURE_COLS = ["Age", "Gender", "Education", "SES", "MMSE", "CDR", "eTIV", "nWBV", "ASF"]
TARGET_COL   = "Group"
CLASS_ORDER  = ["CN", "MCI", "AD"]   # CN=0, MCI=1, AD=2


def load_data(path: str = "data/alzheimer_data.csv") -> pd.DataFrame:
    df = pd.read_csv(path)
    df.dropna(inplace=True)
    return df


def encode_gender(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["Gender"] = df["Gender"].map({"M": 1, "F": 0})
    return df


def encode_target(df: pd.DataFrame) -> tuple[pd.DataFrame, LabelEncoder]:
    le = LabelEncoder()
    le.classes_ = np.array(CLASS_ORDER)
    df = df.copy()
    df[TARGET_COL] = le.transform(df[TARGET_COL])
    return df, le


def preprocess(path: str = "data/alzheimer_data.csv",
               test_size: float = 0.2,
               save_scaler: bool = False):
    """
    Full preprocessing pipeline.

    Returns
    -------
    X_train, X_test, y_train, y_test, scaler, label_encoder
    """
    df = load_data(path)
    df = encode_gender(df)
    df, le = encode_target(df)

    X = df[FEATURE_COLS].values
    y = df[TARGET_COL].values

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=42, stratify=y
    )

    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test  = scaler.transform(X_test)

    if save_scaler:
        os.makedirs("models", exist_ok=True)
        joblib.dump(scaler, "models/scaler.pkl")
        joblib.dump(le,     "models/label_encoder.pkl")
        print("Scaler and label encoder saved to models/")

    return X_train, X_test, y_train, y_test, scaler, le


if __name__ == "__main__":
    X_train, X_test, y_train, y_test, scaler, le = preprocess(save_scaler=True)
    print(f"Train: {X_train.shape}  |  Test: {X_test.shape}")
    print(f"Classes: {le.classes_}")
