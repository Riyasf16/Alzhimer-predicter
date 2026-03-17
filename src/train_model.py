"""
Model training: Logistic Regression, Random Forest, SVM, XGBoost.
Evaluates all models, selects best by ROC-AUC, saves model + scaler.
"""

import os
import sys
import numpy as np
import joblib
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from xgboost import XGBClassifier
from sklearn.metrics import (
    accuracy_score, classification_report,
    roc_auc_score, confusion_matrix
)
from sklearn.model_selection import cross_val_score

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.data_preprocessing import preprocess

CLASS_NAMES = ["CN", "MCI", "AD"]


def get_models() -> dict:
    return {
        "Logistic Regression": LogisticRegression(max_iter=1000, random_state=42),
        "Random Forest":       RandomForestClassifier(n_estimators=200, random_state=42),
        "SVM":                 SVC(probability=True, random_state=42),
        "XGBoost":             XGBClassifier(
                                   n_estimators=200, use_label_encoder=False,
                                   eval_metric="mlogloss", random_state=42, verbosity=0
                               ),
    }


def train_and_evaluate(save_dir: str = "models"):
    os.makedirs(save_dir, exist_ok=True)

    X_train, X_test, y_train, y_test, scaler, le = preprocess(save_scaler=True)

    models   = get_models()
    results  = {}
    best_auc = -1
    best_name = None
    best_model = None

    print("=" * 60)
    print("  Alzheimer's Stage Prediction – Model Training")
    print("=" * 60)

    for name, model in models.items():
        # 5-fold CV accuracy
        cv_scores = cross_val_score(model, X_train, y_train, cv=5, scoring="accuracy")
        model.fit(X_train, y_train)

        y_pred  = model.predict(X_test)
        y_proba = model.predict_proba(X_test)

        acc  = accuracy_score(y_test, y_pred)
        auc  = roc_auc_score(y_test, y_proba, multi_class="ovr", average="macro")
        cm   = confusion_matrix(y_test, y_pred)

        results[name] = {
            "model":    model,
            "accuracy": acc,
            "auc":      auc,
            "cv_mean":  cv_scores.mean(),
            "cv_std":   cv_scores.std(),
            "cm":       cm,
            "report":   classification_report(y_test, y_pred, target_names=CLASS_NAMES),
        }

        print(f"\n📌 {name}")
        print(f"   CV Accuracy : {cv_scores.mean():.4f} ± {cv_scores.std():.4f}")
        print(f"   Test Acc    : {acc:.4f}")
        print(f"   ROC-AUC    : {auc:.4f}")
        print(results[name]["report"])

        if auc > best_auc:
            best_auc   = auc
            best_name  = name
            best_model = model

    # Save best model
    joblib.dump(best_model, os.path.join(save_dir, "best_model.pkl"))
    # Save all models for comparison page
    joblib.dump(results,    os.path.join(save_dir, "all_results.pkl"))

    print("=" * 60)
    print(f"✅ Best model: {best_name}  (ROC-AUC = {best_auc:.4f})")
    print(f"   Saved to {save_dir}/best_model.pkl")
    print("=" * 60)

    return results, best_name, best_model, scaler, le


if __name__ == "__main__":
    train_and_evaluate()
