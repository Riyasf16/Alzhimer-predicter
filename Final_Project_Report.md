# FINAL YEAR PROJECT REPORT

## ALZHEIMER'S EARLY STAGE PREDICTION USING MACHINE LEARNING

**Department of Computer Science**
**BSc Computer Science – Final Year Project 2025-2026**

---

## TABLE OF CONTENTS

1. Abstract
2. Introduction
3. Objective of the Project
4. Scope of the Project
5. Literature Survey
6. Problem Statement
7. Proposed Methodology
8. System Specification
9. System Architecture Block Diagram
10. Tools and Technologies Used
11. Implementation Status
12. System Design
13. System Diagram
14. Queries

---

## 1. ABSTRACT

1. **Alzheimer's disease** is a progressive brain disorder that slowly destroys memory and thinking skills, affecting millions of elderly individuals worldwide. Early detection of Alzheimer's is critical for timely intervention, yet current diagnosis methods are often expensive, time-consuming, and require specialized clinical expertise that is not always accessible to every patient.

2. This project presents a **machine learning-based web application** that predicts the early stages of Alzheimer's disease by analysing clinical, demographic, and brain-scan features such as Age, Gender, Education, MMSE (Mini-Mental State Exam) score, CDR (Clinical Dementia Rating), eTIV (Estimated Total Intracranial Volume), nWBV (Normalized Whole Brain Volume), and ASF (Atlas Scaling Factor). The system classifies patients into three stages: **Cognitively Normal (CN)**, **Mild Cognitive Impairment (MCI)**, and **Alzheimer's Disease (AD)**.

3. The system employs **four classification algorithms** — Logistic Regression, Random Forest Classifier, Support Vector Machine (SVM), and XGBoost Classifier — and automatically selects the best-performing model based on ROC-AUC score. The data is preprocessed using StandardScaler for feature normalization and LabelEncoder for target encoding, with 5-fold cross-validation ensuring model robustness.

4. The final application is built using **Streamlit** as a user-friendly web interface, allowing healthcare professionals and researchers to input patient data and receive instant predictions with confidence scores and clinical interpretation, thereby acting as a clinical decision support tool for early Alzheimer's detection.

---

## 2. INTRODUCTION

1. **Alzheimer's disease (AD)** is the most common cause of dementia, accounting for 60-80% of all dementia cases globally. According to the World Health Organization, over 55 million people worldwide live with dementia, and Alzheimer's disease is the leading cause. The disease gradually impairs memory, reasoning, and the ability to carry out day-to-day activities. As the global elderly population continues to grow, the number of Alzheimer's patients is expected to triple by 2050, making early detection more important than ever.

2. **Current diagnostic challenges** include the fact that traditional diagnosis relies on expensive neuroimaging (PET scans, MRI), cerebrospinal fluid analysis, and detailed neuropsychological testing performed by specialists. Many patients in rural or underserved areas do not have access to these resources. Furthermore, Alzheimer's symptoms in their early stages — particularly Mild Cognitive Impairment (MCI) — are subtle and often mistaken for normal aging, leading to late diagnosis when treatment options are limited.

3. **Machine learning offers a promising solution** by building predictive models that can learn patterns from clinical and demographic data to classify patients into different stages of Alzheimer's disease. By training models on features such as cognitive test scores (MMSE), dementia ratings (CDR), and brain volume measurements (nWBV, eTIV), the system can identify early warning signs that might be overlooked in routine clinical assessments. This project utilizes multiple ML algorithms and compares their performance to determine the most accurate predictor.

4. **This project aims to bridge the gap** between advanced machine learning techniques and practical clinical use by developing a web-based prediction tool using Streamlit. The application provides an easy-to-use interface where clinicians can enter patient details and instantly receive a prediction of the patient's Alzheimer's stage along with confidence percentages and clinical interpretation notes. The tool serves as a decision-support system, not a replacement for professional diagnosis, but a means to flag at-risk individuals for further evaluation.

---

## 3. OBJECTIVE OF THE PROJECT

1. To develop a machine learning model that can accurately classify patients into three stages of Alzheimer's disease: Cognitively Normal (CN), Mild Cognitive Impairment (MCI), and Alzheimer's Disease (AD).

2. To compare the performance of multiple classification algorithms — Logistic Regression, Random Forest, SVM, and XGBoost — and automatically select the best model based on ROC-AUC score and test accuracy.

3. To build a user-friendly, interactive web application using Streamlit that enables healthcare professionals to input clinical data and receive real-time predictions with confidence scores and clinical interpretation.

4. To perform Exploratory Data Analysis (EDA) and visualize data patterns, correlations, and distributions to provide insights into the key features that contribute to Alzheimer's stage classification.

5. To create a system that demonstrates how machine learning can assist in early detection of Alzheimer's disease, potentially enabling timely medical intervention and improved patient outcomes.

---

## 4. SCOPE OF THE PROJECT

1. The system supports classification into three Alzheimer's stages (CN, MCI, AD) using nine clinical features: Age, Gender, Education, Socioeconomic Status (SES), MMSE score, CDR rating, eTIV, nWBV, and ASF.

2. The project includes a complete EDA module with interactive visualizations including pie charts, box plots, histograms, scatter plots, and correlation heatmaps to help users understand the data distribution and feature relationships.

3. The application provides a model performance comparison page showing confusion matrices, ROC curves (One-vs-Rest), classification reports, and accuracy/AUC bar charts for all four trained models.

4. The prediction module includes not only the predicted stage and confidence score but also a probability distribution across all three classes and clinical interpretation notes with recommendations (e.g., routine monitoring, lifestyle interventions, or specialist referral).

5. The project is designed as a research and educational tool; it is not intended to replace professional medical diagnosis but to act as a clinical decision support system for healthcare practitioners and researchers in the field of Alzheimer's disease detection.

---

## 5. LITERATURE SURVEY

1. **Sperling et al. (2011)** – "Toward defining the preclinical stages of Alzheimer's disease" published in Alzheimer's & Dementia. This foundational paper proposed a framework for classifying the earliest stages of Alzheimer's disease, identifying biomarker-based stages before clinical symptoms appear. The research highlighted the importance of detecting Mild Cognitive Impairment (MCI) as an intermediate stage, which directly inspired the three-class classification approach (CN, MCI, AD) used in this project.

2. **Marcus et al. (2007)** – "Open Access Series of Imaging Studies (OASIS): Cross-sectional MRI Data in Young, Middle-Aged, Nondemented and Demented Older Adults." This study introduced the OASIS dataset, which provides MRI-derived brain measurements along with clinical features such as MMSE and CDR scores. The dataset structure and feature set used in this project (eTIV, nWBV, ASF, CDR, MMSE) are directly inspired by the OASIS data format, making the synthetic dataset used in this project clinically realistic.

3. **Battineni et al. (2020)** – "Machine learning in medicine: Performance calculation of dementia prediction by support vector machine (SVM)." Published in the journal Informatics in Medicine Unlocked, this study demonstrated that SVM classifiers can achieve high accuracy in classifying dementia stages from clinical data. The study confirmed that features like CDR and MMSE are strong predictors of cognitive decline, validating the feature selection approach adopted in this project.

4. **Nanni et al. (2020)** – "Comparison of transfer learning and conventional machine learning applied to structural brain MRI for the early diagnosis and prognosis of Alzheimer's disease." This paper compared traditional ML methods (Random Forest, SVM) with deep learning approaches for Alzheimer's classification. The findings showed that ensemble methods like Random Forest and boosting algorithms (XGBoost) achieve competitive results even without deep learning, which supports the choice of algorithms used in this project.

5. **Tanveer et al. (2020)** – "Machine learning techniques for the diagnosis of Alzheimer's disease: A review." Published in ACM Computing Surveys, this comprehensive review examined over 100 studies on ML-based Alzheimer's diagnosis. The review identified key features (cognitive test scores, brain volumetric measurements, demographic variables) and algorithms (Logistic Regression, Random Forest, SVM, ensemble methods) that yield the best results, providing the foundation for the methodology adopted in this project.

---

## 6. PROBLEM STATEMENT

1. Alzheimer's disease affects over 55 million people globally, and early detection remains extremely challenging because early symptoms like mild memory loss and confusion are frequently dismissed as normal aging.

2. Current diagnostic procedures require expensive neuroimaging techniques (MRI, PET scans) and access to specialized neurologists, making timely diagnosis inaccessible to a large portion of the population, especially in rural and developing areas.

3. There is a critical need for an affordable, accessible, and automated tool that can analyse readily available clinical and demographic data to predict the stage of Alzheimer's disease, enabling early intervention.

4. The Mild Cognitive Impairment (MCI) stage is the most important stage to detect because patients in this stage still have a chance to slow disease progression through medication, lifestyle changes, and cognitive therapy — but without detection, this window of opportunity is lost.

5. This project addresses this problem by developing an ML-based prediction system that takes routinely collected clinical features (cognitive test scores, brain volume measurements, demographic data) and classifies patients into CN, MCI, or AD stages in real time through a simple web interface.

---

## 7. PROPOSED METHODOLOGY

1. **Data Collection & Generation**: The project uses an OASIS-inspired synthetic dataset of 600 patient records (200 CN, 200 MCI, 200 AD) with nine clinical features (Age, Gender, Education, SES, MMSE, CDR, eTIV, nWBV, ASF). The dataset is generated using clinically realistic parameter distributions based on published medical literature.

2. **Data Preprocessing**: The raw data undergoes several transformation steps:
   - Missing values are removed using `dropna()`
   - Gender is encoded as binary (M=1, F=0)
   - Target labels (CN, MCI, AD) are encoded as integers (0, 1, 2) using LabelEncoder
   - All features are standardized using StandardScaler to bring them to a common scale
   - Data is split into 80% training and 20% testing sets with stratified sampling to maintain class balance

3. **Model Training & Evaluation**: Four classification algorithms are trained and compared:
   - **Logistic Regression** (max_iter=1000) – baseline linear classifier
   - **Random Forest** (200 estimators) – ensemble bagging method
   - **SVM** (with probability=True) – support vector classifier
   - **XGBoost** (200 estimators, mlogloss evaluation) – gradient boosting method
   - Each model undergoes **5-fold cross-validation** for robust accuracy estimation
   - Models are evaluated on accuracy, ROC-AUC (macro One-vs-Rest), confusion matrix, and classification report

4. **Best Model Selection**: The model with the highest ROC-AUC score on the test set is automatically selected and saved as the production model using `joblib`. The scaler and label encoder are also saved for consistent prediction preprocessing.

5. **Web Application Deployment**: The final model is deployed via a Streamlit multi-page web application with four pages:
   - **Home** – project overview and feature descriptions
   - **EDA & Insights** – interactive charts and data exploration
   - **Predict Stage** – input form for patient data with real-time prediction, confidence scores, and probability bar charts
   - **Model Performance** – side-by-side comparison of all models with confusion matrices, ROC curves, and classification reports

---

## 8. SYSTEM SPECIFICATION

### Hardware Requirements

| Component | Minimum Requirement |
|-----------|-------------------|
| Processor | Intel Core i3 or equivalent |
| RAM | 4 GB |
| Hard Disk | 500 MB free space |
| Display | 1366 × 768 resolution |
| Internet | Required for dependency installation |

### Software Requirements

| Component | Specification |
|-----------|--------------|
| Operating System | Windows 10/11, Linux, or macOS |
| Programming Language | Python 3.9+ |
| IDE | VS Code / PyCharm / any text editor |
| Web Framework | Streamlit 1.32.0 |
| ML Libraries | Scikit-learn 1.4.1, XGBoost 2.0.3 |
| Data Libraries | Pandas 2.2.1, NumPy 1.26.4 |
| Visualization | Plotly 5.20.0, Matplotlib 3.8.3, Seaborn 0.13.2 |
| Browser | Chrome, Firefox, or Edge (latest version) |

---

## 9. SYSTEM ARCHITECTURE BLOCK DIAGRAM

```
┌─────────────────────────────────────────────────────────────────────────┐
│                     ALZHEIMER'S STAGE PREDICTION SYSTEM                │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  ┌──────────────────┐                                                   │
│  │   DATA LAYER     │                                                   │
│  │                  │                                                   │
│  │  alzheimer_data  │──────────┐                                        │
│  │   .csv (600      │          │                                        │
│  │    records)      │          ▼                                        │
│  └──────────────────┘  ┌───────────────────┐                            │
│                        │  PREPROCESSING    │                            │
│                        │  LAYER            │                            │
│                        │                   │                            │
│                        │ • Load CSV Data   │                            │
│                        │ • Drop NaN values │                            │
│                        │ • Encode Gender   │                            │
│                        │ • Encode Labels   │                            │
│                        │ • StandardScaler  │                            │
│                        │ • Train/Test      │                            │
│                        │   Split (80/20)   │                            │
│                        └────────┬──────────┘                            │
│                                 │                                       │
│                                 ▼                                       │
│  ┌──────────────────────────────────────────────────────────┐           │
│  │              MODEL TRAINING LAYER                        │           │
│  │                                                          │           │
│  │  ┌──────────────┐ ┌──────────────┐ ┌────────┐ ┌───────┐│           │
│  │  │  Logistic    │ │  Random      │ │  SVM   │ │XGBoost││           │
│  │  │  Regression  │ │  Forest      │ │        │ │       ││           │
│  │  └──────┬───────┘ └──────┬───────┘ └───┬────┘ └──┬────┘│           │
│  │         │                │              │          │      │           │
│  │         └──────┬─────────┴──────┬───────┴──────┬───┘      │           │
│  │                │                │              │           │           │
│  │                ▼                ▼              ▼           │           │
│  │        ┌─────────────────────────────────────────┐        │           │
│  │        │   5-Fold Cross-Validation + Evaluation  │        │           │
│  │        │   Accuracy | ROC-AUC | Confusion Matrix │        │           │
│  │        └──────────────────┬──────────────────────┘        │           │
│  └───────────────────────────┼───────────────────────────────┘           │
│                              │                                           │
│                              ▼                                           │
│                 ┌────────────────────────┐                               │
│                 │  BEST MODEL SELECTION  │                               │
│                 │  (Highest ROC-AUC)     │                               │
│                 │                        │                               │
│                 │  Saved as:             │                               │
│                 │  • best_model.pkl      │                               │
│                 │  • scaler.pkl          │                               │
│                 │  • label_encoder.pkl   │                               │
│                 └───────────┬────────────┘                               │
│                             │                                            │
│                             ▼                                            │
│  ┌──────────────────────────────────────────────────────────────────┐    │
│  │               STREAMLIT WEB APPLICATION LAYER                    │    │
│  │                                                                  │    │
│  │  ┌──────────┐ ┌──────────────┐ ┌──────────────┐ ┌────────────┐ │    │
│  │  │  🏠 Home │ │ 📊 EDA &    │ │ 🧠 Predict  │ │ 📈 Model   │ │    │
│  │  │  Page    │ │  Insights    │ │  Stage       │ │ Performance│ │    │
│  │  │          │ │              │ │              │ │            │ │    │
│  │  │ Overview │ │ Pie Charts   │ │ Input Form   │ │ Comparison │ │    │
│  │  │ Features │ │ Box Plots    │ │ Prediction   │ │ Confusion  │ │    │
│  │  │ Stage    │ │ Histograms   │ │ Confidence   │ │ ROC Curves │ │    │
│  │  │ Info     │ │ Scatter      │ │ Clinical     │ │ Reports    │ │    │
│  │  │          │ │ Heatmap      │ │ Notes        │ │ Accuracy   │ │    │
│  │  └──────────┘ └──────────────┘ └──────────────┘ └────────────┘ │    │
│  └──────────────────────────────────────────────────────────────────┘    │
│                              │                                           │
│                              ▼                                           │
│                   ┌─────────────────────┐                                │
│                   │    END USER         │                                │
│                   │  (Doctor/Clinician/ │                                │
│                   │   Researcher)       │                                │
│                   └─────────────────────┘                                │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 10. TOOLS AND TECHNOLOGIES USED

1. **Python 3.9+**: The core programming language used for the entire project. Python is chosen for its extensive ecosystem of machine learning libraries, ease of use, and rapid prototyping capabilities. All data processing, model training, and web application code is written in Python.

2. **Scikit-learn 1.4.1**: Used for implementing machine learning algorithms (Logistic Regression, Random Forest, SVM), data preprocessing (StandardScaler, LabelEncoder, train_test_split), model evaluation (accuracy_score, classification_report, confusion_matrix, roc_auc_score, roc_curve), and cross-validation (cross_val_score).

3. **XGBoost 2.0.3**: Used for the XGBoost Classifier implementation. XGBoost is a gradient boosting framework that provides highly efficient, flexible, and portable machine learning. It is used as one of the four candidate models and often achieves the highest prediction accuracy due to its boosting mechanism.

4. **Streamlit 1.32.0**: The web framework used to build the interactive front-end of the application. Streamlit allows rapid development of data-driven web applications without requiring HTML/CSS/JavaScript knowledge. It provides widgets for forms, sliders, selectboxes, and seamless integration with Plotly charts.

5. **Pandas 2.2.1 & NumPy 1.26.4**: Pandas is used for data loading (CSV), manipulation, cleaning, and DataFrame operations. NumPy is used for numerical computations, array operations, and data generation for the synthetic dataset. Together, they form the backbone of the data processing pipeline.

6. **Plotly 5.20.0**: Used for creating interactive visualizations in the web application, including pie charts (class distribution), box plots (age distribution), histograms (MMSE distribution), scatter plots (brain volume vs. MMSE), bar charts (CDR distribution, accuracy comparison), heatmaps (correlation matrix, confusion matrix), and ROC curves.

7. **Matplotlib 3.8.3 & Seaborn 0.13.2**: Matplotlib serves as the foundational plotting library, while Seaborn provides additional statistical visualization capabilities. Both are used alongside Plotly for creating publication-quality charts and supplementary visualizations.

8. **Joblib 1.3.2**: Used for saving (serializing) and loading (deserializing) the trained machine learning models, scaler, and label encoder as `.pkl` files. This allows the web application to load pre-trained models instantly without retraining.

9. **Visual Studio Code**: The integrated development environment (IDE) used for writing, debugging, and testing all project code. VS Code provides Python extensions, integrated terminal, and Git support for efficient development.

10. **Git & GitHub**: Used for version control and source code management, enabling collaborative development and maintaining a complete history of project changes.

---

## 11. IMPLEMENTATION STATUS

1. **Data Generation Module (Complete)**: The `src/generate_dataset.py` script generates an OASIS-inspired synthetic dataset of 600 records with clinically realistic distributions for all nine features across three Alzheimer's stages (CN, MCI, AD). The dataset is saved as `data/alzheimer_data.csv` and is ready for preprocessing.

2. **Data Preprocessing Module (Complete)**: The `src/data_preprocessing.py` module implements the full preprocessing pipeline — loading CSV data, dropping missing values, encoding gender (M=1, F=0), encoding target labels (CN=0, MCI=1, AD=2), applying StandardScaler normalization, and performing stratified train/test split (80/20). The scaler and label encoder are saved to the `models/` directory.

3. **Model Training Module (Complete)**: The `src/train_model.py` script trains all four models (Logistic Regression, Random Forest, SVM, XGBoost), performs 5-fold cross-validation, evaluates each model on accuracy, ROC-AUC, confusion matrix, and classification report, and automatically saves the best model as `models/best_model.pkl`. All model results are saved as `models/all_results.pkl` for the comparison dashboard.

4. **Prediction Module (Complete)**: The `src/predict.py` module provides a `predict_single()` function that accepts a dictionary of patient features, loads the pre-trained model and scaler, preprocesses the input, and returns the predicted stage, label, confidence score, and per-class probabilities.

5. **Web Application (Complete)**: The `app.py` file implements a full-featured Streamlit multi-page application with four pages: Home (project overview), EDA & Insights (interactive data exploration), Predict Stage (patient input form with real-time prediction), and Model Performance (model comparison dashboard with confusion matrices, ROC curves, and classification reports). The application features a dark theme with custom CSS styling.

---

## 12. SYSTEM DESIGN

### 12.1 Module Description

| Module | File | Description |
|--------|------|-------------|
| Data Generator | `src/generate_dataset.py` | Generates 600 synthetic patient records with clinically realistic feature distributions |
| Data Preprocessor | `src/data_preprocessing.py` | Loads, cleans, encodes, scales data and performs train/test split |
| Model Trainer | `src/train_model.py` | Trains 4 ML models, evaluates performance, selects and saves the best model |
| Predictor | `src/predict.py` | Loads saved model and provides single-patient prediction functionality |
| Web Application | `app.py` | Streamlit-based multi-page web interface with EDA, prediction, and model comparison |

### 12.2 Data Flow

1. **Input Stage**: Raw clinical data (CSV file) or user-entered patient features through the web form.
2. **Preprocessing Stage**: Data is cleaned, encoded (gender binary encoding, label encoding), and normalized using StandardScaler.
3. **Model Training Stage**: Four ML algorithms are trained on preprocessed training data with 5-fold cross-validation.
4. **Evaluation Stage**: Models are evaluated using accuracy, ROC-AUC, confusion matrix, and classification report. Best model is selected by highest ROC-AUC.
5. **Prediction Stage**: User inputs patient data → preprocessing → model prediction → output stage name (CN/MCI/AD), confidence percentage, class probabilities, and clinical interpretation.

### 12.3 Class Descriptions

| Class Label | Full Name | CDR Range | MMSE Range | Key Characteristics |
|-------------|-----------|-----------|------------|---------------------|
| CN | Cognitively Normal | 0.0 | 24-30 | No memory problems, healthy brain volumes |
| MCI | Mild Cognitive Impairment | 0.5-1.0 | 18-28 | Noticeable memory decline, early warning stage |
| AD | Alzheimer's Disease | 1.0-3.0 | 0-26 | Significant cognitive decline, reduced brain volume |

### 12.4 Feature Descriptions

| Feature | Type | Range | Clinical Significance |
|---------|------|-------|----------------------|
| Age | Integer | 60-90 | Older age increases Alzheimer's risk |
| Gender | Categorical | M/F | Prevalence differences between genders |
| Education | Integer | 6-20 yrs | Higher education may delay onset |
| SES | Integer | 1-5 | Lower socioeconomic status → higher risk |
| MMSE | Integer | 0-30 | Cognitive function score; <24 = impairment |
| CDR | Float | 0.0-3.0 | Clinical dementia severity rating |
| eTIV | Float | 900-2100 cm³ | Total brain volume; decreases with atrophy |
| nWBV | Float | 0.50-0.95 | Relative brain volume; key biomarker |
| ASF | Float | 0.80-1.80 | MRI normalization factor for head size |

---

## 13. SYSTEM DIAGRAM

### 13.1 Data Flow Diagram (DFD) – Level 0

```
                    ┌──────────────────┐
                    │   Patient Data   │
                    │   (Clinical      │
                    │    Features)     │
                    └────────┬─────────┘
                             │
                             ▼
┌───────────┐    ┌───────────────────────┐    ┌──────────────────┐
│  Dataset  │───▶│  ALZHEIMER'S STAGE   │───▶│  Prediction      │
│  (CSV)    │    │  PREDICTION SYSTEM   │    │  Result          │
└───────────┘    └───────────────────────┘    │  (CN / MCI / AD) │
                             │                └──────────────────┘
                             ▼
                 ┌───────────────────────┐
                 │  EDA Reports &       │
                 │  Model Performance   │
                 │  Visualizations      │
                 └───────────────────────┘
```

### 13.2 Data Flow Diagram (DFD) – Level 1

```
┌──────────┐         ┌───────────────┐         ┌───────────────────┐
│  CSV     │────────▶│ 1.0 Load &   │────────▶│  Clean Dataset    │
│  Dataset │         │    Clean Data │         │  (No null values) │
└──────────┘         └───────────────┘         └────────┬──────────┘
                                                        │
                                                        ▼
                                               ┌────────────────────┐
                                               │ 2.0 Encode &      │
                                               │     Scale Features │
                                               └────────┬───────────┘
                                                        │
                              ┌──────────────────────────┤
                              │                          │
                              ▼                          ▼
                     ┌─────────────────┐       ┌─────────────────┐
                     │  Training Set   │       │   Test Set      │
                     │  (80%)          │       │   (20%)         │
                     └────────┬────────┘       └────────┬────────┘
                              │                          │
                              ▼                          │
                     ┌─────────────────┐                 │
                     │ 3.0 Train       │                 │
                     │     Models      │                 │
                     │ (LR, RF,        │                 │
                     │  SVM, XGBoost)  │                 │
                     └────────┬────────┘                 │
                              │                          │
                              ▼                          ▼
                     ┌──────────────────────────────────────┐
                     │ 4.0 Evaluate Models                  │
                     │ (Accuracy, AUC, Confusion Matrix)    │
                     └──────────────────┬───────────────────┘
                                        │
                                        ▼
                              ┌─────────────────┐
                              │ 5.0 Select Best │
                              │     Model       │
                              │ (Max ROC-AUC)   │
                              └────────┬────────┘
                                       │
                          ┌────────────┴─────────────┐
                          ▼                          ▼
                 ┌──────────────────┐     ┌────────────────────┐
                 │  Saved Model     │     │ 6.0 Web App       │
                 │  (.pkl files)    │     │     Interface      │
                 └──────────────────┘     │  (Streamlit)       │
                                          └─────────┬──────────┘
                                                    │
                                    ┌───────────────┼───────────────┐
                                    ▼               ▼               ▼
                            ┌────────────┐ ┌──────────────┐ ┌──────────────┐
                            │ EDA &      │ │ Predict      │ │ Model        │
                            │ Insights   │ │ Stage        │ │ Performance  │
                            │ Page       │ │ Page         │ │ Page         │
                            └────────────┘ └──────────────┘ └──────────────┘
```

### 13.3 Use Case Diagram

```
                        ALZHEIMER'S PREDICTION SYSTEM
                    ┌─────────────────────────────────────┐
                    │                                     │
  ┌─────────┐      │  ┌──────────────────────────────┐   │
  │         │──────│──│  View Home Page (Overview)    │   │
  │         │      │  └──────────────────────────────┘   │
  │         │      │                                     │
  │         │      │  ┌──────────────────────────────┐   │
  │  User   │──────│──│  Explore EDA & Insights       │   │
  │(Doctor/ │      │  └──────────────────────────────┘   │
  │Clinician│      │                                     │
  │ /       │      │  ┌──────────────────────────────┐   │
  │Researcher)────│──│  Predict Alzheimer's Stage     │   │
  │         │      │  └──────────────────────────────┘   │
  │         │      │                                     │
  │         │      │  ┌──────────────────────────────┐   │
  │         │──────│──│  View Model Performance       │   │
  └─────────┘      │  └──────────────────────────────┘   │
                    │                                     │
                    └─────────────────────────────────────┘
```

---

## 14. QUERIES

### 14.1 Data Loading and Inspection Queries

1. **Load the dataset from CSV file**:
   ```python
   df = pd.read_csv("data/alzheimer_data.csv")
   print(df.head())
   ```

2. **Check for missing values in the dataset**:
   ```python
   print(df.isnull().sum())
   df.dropna(inplace=True)
   ```

3. **Display dataset shape and column data types**:
   ```python
   print(f"Shape: {df.shape}")
   print(df.dtypes)
   ```

4. **View descriptive statistics of all numerical features**:
   ```python
   print(df.describe().T.round(3))
   ```

5. **Check class distribution (CN, MCI, AD counts)**:
   ```python
   print(df["Group"].value_counts())
   ```

### 14.2 Data Preprocessing Queries

1. **Encode gender column (M=1, F=0)**:
   ```python
   df["Gender"] = df["Gender"].map({"M": 1, "F": 0})
   ```

2. **Encode target labels using LabelEncoder**:
   ```python
   le = LabelEncoder()
   le.classes_ = np.array(["CN", "MCI", "AD"])
   df["Group"] = le.transform(df["Group"])
   ```

3. **Apply StandardScaler to feature columns**:
   ```python
   scaler = StandardScaler()
   X_train = scaler.fit_transform(X_train)
   X_test = scaler.transform(X_test)
   ```

4. **Perform stratified train-test split**:
   ```python
   X_train, X_test, y_train, y_test = train_test_split(
       X, y, test_size=0.2, random_state=42, stratify=y
   )
   ```

5. **Save scaler and label encoder to disk**:
   ```python
   joblib.dump(scaler, "models/scaler.pkl")
   joblib.dump(le, "models/label_encoder.pkl")
   ```

### 14.3 Model Training Queries

1. **Train Logistic Regression model**:
   ```python
   lr = LogisticRegression(max_iter=1000, random_state=42)
   lr.fit(X_train, y_train)
   y_pred = lr.predict(X_test)
   ```

2. **Train Random Forest Classifier**:
   ```python
   rf = RandomForestClassifier(n_estimators=200, random_state=42)
   rf.fit(X_train, y_train)
   y_pred = rf.predict(X_test)
   ```

3. **Train Support Vector Machine (SVM)**:
   ```python
   svm = SVC(probability=True, random_state=42)
   svm.fit(X_train, y_train)
   y_pred = svm.predict(X_test)
   ```

4. **Train XGBoost Classifier**:
   ```python
   xgb = XGBClassifier(
       n_estimators=200, use_label_encoder=False,
       eval_metric="mlogloss", random_state=42, verbosity=0
   )
   xgb.fit(X_train, y_train)
   y_pred = xgb.predict(X_test)
   ```

5. **Perform 5-fold cross-validation**:
   ```python
   cv_scores = cross_val_score(model, X_train, y_train, cv=5, scoring="accuracy")
   print(f"CV Accuracy: {cv_scores.mean():.4f} ± {cv_scores.std():.4f}")
   ```

### 14.4 Model Evaluation Queries

1. **Calculate accuracy score on test data**:
   ```python
   acc = accuracy_score(y_test, y_pred)
   print(f"Test Accuracy: {acc:.4f}")
   ```

2. **Generate confusion matrix**:
   ```python
   cm = confusion_matrix(y_test, y_pred)
   print(cm)
   ```

3. **Generate classification report (precision, recall, F1)**:
   ```python
   report = classification_report(y_test, y_pred, target_names=["CN", "MCI", "AD"])
   print(report)
   ```

4. **Calculate ROC-AUC score (One-vs-Rest)**:
   ```python
   y_proba = model.predict_proba(X_test)
   auc = roc_auc_score(y_test, y_proba, multi_class="ovr", average="macro")
   print(f"ROC-AUC: {auc:.4f}")
   ```

5. **Save best model to disk using joblib**:
   ```python
   joblib.dump(best_model, "models/best_model.pkl")
   print("Best model saved successfully!")
   ```

### 14.5 Prediction Queries

1. **Load saved model and scaler for prediction**:
   ```python
   model = joblib.load("models/best_model.pkl")
   scaler = joblib.load("models/scaler.pkl")
   ```

2. **Prepare single patient input for prediction**:
   ```python
   patient = [75, 0, 14, 2, 23, 0.5, 1430.0, 0.71, 1.25]
   X_input = scaler.transform(np.array(patient).reshape(1, -1))
   ```

3. **Predict the Alzheimer's stage for a patient**:
   ```python
   pred_idx = model.predict(X_input)[0]
   stage = ["CN", "MCI", "AD"][pred_idx]
   print(f"Predicted Stage: {stage}")
   ```

4. **Get prediction probabilities for all three classes**:
   ```python
   proba = model.predict_proba(X_input)[0]
   for cls, prob in zip(["CN", "MCI", "AD"], proba):
       print(f"  {cls}: {prob:.2%}")
   ```

5. **Run prediction with clinical interpretation**:
   ```python
   result = predict_single({
       "Age": 75, "Gender": "F", "Education": 14, "SES": 2,
       "MMSE": 23, "CDR": 0.5, "eTIV": 1430.0, "nWBV": 0.71, "ASF": 1.25
   })
   print(f"Stage: {result['stage']} – {result['label']}")
   print(f"Confidence: {result['confidence']:.2%}")
   ```

---

## REFERENCES

1. Sperling, R.A., Aisen, P.S., Beckett, L.A., et al. (2011). "Toward defining the preclinical stages of Alzheimer's disease." Alzheimer's & Dementia, 7(3), 280-292.

2. Marcus, D.S., Wang, T.H., Parker, J., et al. (2007). "Open Access Series of Imaging Studies (OASIS): Cross-Sectional MRI Data in Young, Middle Aged, Nondemented and Demented Older Adults." Journal of Cognitive Neuroscience, 19(9), 1498-1507.

3. Battineni, G., Sagaro, G.G., Chinatalapudi, N., Amenta, F. (2020). "Machine learning in medicine: Performance calculation of dementia prediction by support vector machine." Informatics in Medicine Unlocked, 16, 100200.

4. Nanni, L., Ghidoni, S., Brahnam, S. (2020). "Comparison of transfer learning and conventional machine learning applied to structural brain MRI for the early diagnosis and prognosis of Alzheimer's disease." Frontiers in Neurology, 11, 576194.

5. Tanveer, M., Richhariya, B., Khan, R.U., et al. (2020). "Machine learning techniques for the diagnosis of Alzheimer's disease: A review." ACM Computing Surveys, 53(4), 1-35.

6. Scikit-learn: Machine Learning in Python, Pedregosa et al., JMLR 12, pp. 2825-2830, 2011.

7. Streamlit Documentation – https://docs.streamlit.io

8. XGBoost Documentation – https://xgboost.readthedocs.io

---

*Report prepared for BSc Computer Science – Final Year Project, 2025-2026*
