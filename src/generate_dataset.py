"""
OASIS-inspired synthetic Alzheimer's dataset generator.
Generates realistic clinical data for CN / MCI / AD classification.
"""

import numpy as np
import pandas as pd
import os

np.random.seed(42)
N = 600  # total samples

# ── CN: Cognitively Normal (200 samples) ──────────────────────────────────────
cn_n = 200
cn = pd.DataFrame({
    "Age":       np.random.randint(60, 80, cn_n),
    "Gender":    np.random.choice(["M", "F"], cn_n),
    "Education": np.random.randint(12, 20, cn_n),
    "SES":       np.random.choice([1, 2, 3, 4, 5], cn_n),
    "MMSE":      np.clip(np.random.normal(28.5, 1.0, cn_n), 24, 30).astype(int),
    "CDR":       np.zeros(cn_n),
    "eTIV":      np.random.normal(1500, 120, cn_n).round(1),
    "nWBV":      np.clip(np.random.normal(0.78, 0.03, cn_n), 0.68, 0.88).round(4),
    "ASF":       np.clip(np.random.normal(1.18, 0.12, cn_n), 0.90, 1.55).round(4),
    "Group":     "CN",
})

# ── MCI: Mild Cognitive Impairment (200 samples) ──────────────────────────────
mci_n = 200
mci = pd.DataFrame({
    "Age":       np.random.randint(65, 85, mci_n),
    "Gender":    np.random.choice(["M", "F"], mci_n),
    "Education": np.random.randint(8, 18, mci_n),
    "SES":       np.random.choice([1, 2, 3, 4, 5], mci_n),
    "MMSE":      np.clip(np.random.normal(25.0, 2.0, mci_n), 18, 30).astype(int),
    "CDR":       np.random.choice([0.5, 1.0], mci_n, p=[0.7, 0.3]),
    "eTIV":      np.random.normal(1450, 130, mci_n).round(1),
    "nWBV":      np.clip(np.random.normal(0.73, 0.04, mci_n), 0.60, 0.84).round(4),
    "ASF":       np.clip(np.random.normal(1.22, 0.13, mci_n), 0.90, 1.60).round(4),
    "Group":     "MCI",
})

# ── AD: Alzheimer's Disease (200 samples) ─────────────────────────────────────
ad_n = 200
ad = pd.DataFrame({
    "Age":       np.random.randint(70, 90, ad_n),
    "Gender":    np.random.choice(["M", "F"], ad_n),
    "Education": np.random.randint(6, 16, ad_n),
    "SES":       np.random.choice([1, 2, 3, 4, 5], ad_n),
    "MMSE":      np.clip(np.random.normal(19.0, 4.0, ad_n), 0, 26).astype(int),
    "CDR":       np.random.choice([1.0, 2.0, 3.0], ad_n, p=[0.50, 0.35, 0.15]),
    "eTIV":      np.random.normal(1380, 140, ad_n).round(1),
    "nWBV":      np.clip(np.random.normal(0.67, 0.05, ad_n), 0.52, 0.78).round(4),
    "ASF":       np.clip(np.random.normal(1.28, 0.14, ad_n), 0.90, 1.65).round(4),
    "Group":     "AD",
})

# ── Combine & shuffle ──────────────────────────────────────────────────────────
df = pd.concat([cn, mci, ad], ignore_index=True).sample(frac=1, random_state=42).reset_index(drop=True)

os.makedirs("data", exist_ok=True)
df.to_csv("data/alzheimer_data.csv", index=False)
print(f"Dataset saved: {len(df)} rows | Columns: {list(df.columns)}")
print(df["Group"].value_counts())
