# 🧠 Alzheimer's Early Stage Prediction

A machine learning web application to predict the **earlier stages of Alzheimer's disease** using clinical, demographic, and brain-scan features.

## Stages Predicted
| Label | Stage |
|-------|-------|
| CN    | Cognitively Normal |
| MCI   | Mild Cognitive Impairment (early stage) |
| AD    | Alzheimer's Disease |

## Features Used
- **Age**, **Gender**, **Years of Education**, **Socioeconomic Status**
- **MMSE** – Mini-Mental State Exam score (cognitive test)
- **CDR** – Clinical Dementia Rating
- **eTIV** – Estimated Total Intracranial Volume
- **nWBV** – Normalized Whole Brain Volume
- **ASF** – Atlas Scaling Factor

## Project Structure
```
Predict_alzhimer/
├── data/
│   └── alzheimer_data.csv
├── models/
│   └── best_model.pkl
├── src/
│   ├── data_preprocessing.py
│   ├── eda.py
│   ├── train_model.py
│   └── predict.py
├── app.py
├── requirements.txt
└── README.md
```

## Setup & Run

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Train the Model
```bash
python src/train_model.py
```

### 3. Launch the Web App
```bash
streamlit run app.py
```
Then open [http://localhost:8501](http://localhost:8501) in your browser.

## Models Evaluated
- Logistic Regression
- Random Forest Classifier
- Support Vector Machine (SVM)
- XGBoost Classifier

The best model is automatically selected and saved for predictions.
