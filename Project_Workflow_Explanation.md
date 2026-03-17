# 🧠 Alzheimer's Prediction Project — Simple Workflow Explanation

Think of this project like a **smart doctor assistant** that looks at a patient's health data and tells you if they might have Alzheimer's disease or not.

---

## Step 1: Create Fake Patient Data 📋
**File:** `generate_dataset.py`

Since we don't have real hospital data, we **create 600 fake patient records** that look like real ones. Each patient has 9 details:

| What we collect | Why it matters |
|---|---|
| **Age** | Older people have higher risk |
| **Gender** | M or F |
| **Education** | More educated people may get it later |
| **SES** (rich/poor level) | Socioeconomic status |
| **MMSE** (brain test score) | Low score = brain problem |
| **CDR** (dementia rating) | 0 = normal, higher = worse |
| **eTIV** (brain size) | Total brain volume from MRI scan |
| **nWBV** (brain shrinkage) | Smaller = disease progressing |
| **ASF** (head size factor) | Adjusts for different head sizes |

Each patient is labeled as one of 3 groups:
- 🟢 **CN** = Normal (healthy brain)
- 🟡 **MCI** = Mild problem (early warning!)
- 🔴 **AD** = Alzheimer's Disease

---

## Step 2: Clean & Prepare the Data 🧹
**File:** `data_preprocessing.py`

Before giving data to the computer, we clean it:
1. **Remove incomplete records** — if any detail is missing, throw it out
2. **Convert text to numbers** — M→1, F→0, CN→0, MCI→1, AD→2
3. **Normalize all numbers** — Make all values on the same scale (StandardScaler), so Age=75 doesn't overpower nWBV=0.73
4. **Split into two groups** — 80% for **training** (teaching the computer) and 20% for **testing** (checking if it learned correctly)

---

## Step 3: Train 4 Models 🤖
**File:** `train_model.py`

We teach **4 different algorithms** using the training data, like asking 4 different doctors to learn the patterns:

| Model | What it does (simple) |
|---|---|
| **Logistic Regression** | Draws straight lines to separate groups |
| **Random Forest** | 200 decision trees vote together |
| **SVM** | Finds the best boundary between groups |
| **XGBoost** | Learns from mistakes, keeps improving |

Each model is tested with **5-fold cross-validation** — we split the training data 5 ways and test 5 times to make sure it's not just lucky.

---

## Step 4: Pick the Best Model 🏆
**File:** `train_model.py`

We compare all 4 models using:
- **Accuracy** — How many patients did it classify correctly?
- **ROC-AUC** — How well can it tell the 3 groups apart?

The model with the **highest ROC-AUC score wins** and gets saved as `best_model.pkl` (a file the app loads later).

---

## Step 5: Build the Web App 🌐
**File:** `app.py`

We build a **website using Streamlit** with 4 pages:

| Page | What it does |
|---|---|
| **🏠 Home** | Explains the project and features |
| **📊 EDA** | Shows charts — pie charts, box plots, heatmaps to understand the data |
| **🧠 Predict** | You enter a patient's 9 details → click "Predict" → it shows CN/MCI/AD with confidence % |
| **📈 Performance** | Shows how accurate each model is with confusion matrices and ROC curves |

---

## The Big Picture (One Line)

```
Patient Data → Clean It → Teach 4 Models → Pick the Best → Show Results on a Website
```

---

## In Even Simpler Terms 🎯

> **Imagine this:** You go to a doctor. You give your age, brain test scores, and MRI results. Instead of the doctor spending hours analyzing, this app **instantly tells you** whether your brain is healthy (CN), showing early signs (MCI), or has Alzheimer's (AD) — along with how confident it is in that answer.

That's the entire project! 🙌
