"""
Generate Final Year Project PowerPoint Presentation
Alzheimer's Early Stage Prediction Using Machine Learning
Font: Times New Roman | Title: 44pt | Subtitle: 40pt | Content: 28pt
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import os

# ── Font Config ──
FONT_NAME = "Times New Roman"
TITLE_SIZE = Pt(44)
SUBTITLE_SIZE = Pt(40)
CONTENT_SIZE = Pt(28)

# ── Colors ──
DARK_BG    = RGBColor(10, 10, 26)
PURPLE_1   = RGBColor(161, 140, 209)
PURPLE_2   = RGBColor(100, 120, 255)
PINK       = RGBColor(251, 194, 235)
WHITE      = RGBColor(255, 255, 255)
LIGHT_GRAY = RGBColor(200, 200, 210)
MID_GRAY   = RGBColor(170, 170, 170)
GREEN      = RGBColor(0, 176, 155)
YELLOW     = RGBColor(255, 210, 0)
RED        = RGBColor(239, 71, 58)
CARD_BG    = RGBColor(26, 26, 46)
ACCENT_BLUE = RGBColor(22, 33, 62)

prs = Presentation()
prs.slide_width  = Inches(13.333)
prs.slide_height = Inches(7.5)


def set_slide_bg(slide, color=DARK_BG):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_title_bar(slide, title_text):
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), prs.slide_width, Inches(1.2))
    bar.fill.solid()
    bar.fill.fore_color.rgb = RGBColor(30, 25, 60)
    bar.line.fill.background()
    tf = bar.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.6)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.text = title_text
    p.font.size = TITLE_SIZE
    p.font.bold = True
    p.font.color.rgb = PINK
    p.font.name = FONT_NAME
    p.alignment = PP_ALIGN.LEFT


def add_bullet_points(slide, left, top, width, height, points, font_size=CONTENT_SIZE, color=LIGHT_GRAY):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    for i, point in enumerate(points):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = f"• {point}"
        p.font.size = font_size
        p.font.color.rgb = color
        p.font.name = FONT_NAME
        p.space_after = Pt(10)
        p.space_before = Pt(4)
    return txBox


def add_text(slide, left, top, width, height, text, font_size=CONTENT_SIZE, color=LIGHT_GRAY, bold=False, align=PP_ALIGN.LEFT):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = font_size
    p.font.color.rgb = color
    p.font.name = FONT_NAME
    p.font.bold = bold
    p.alignment = align
    return txBox


def add_arch_box(slide, left, top, w, h, text, fill_color=CARD_BG, text_color=WHITE, font_sz=Pt(22)):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, w, h)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    shape.line.color.rgb = PURPLE_2
    shape.line.width = Pt(1.5)
    tf = shape.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = font_sz
    p.font.color.rgb = text_color
    p.font.bold = True
    p.font.name = FONT_NAME
    p.alignment = PP_ALIGN.CENTER
    return shape


# ═══════════════════════════════════════════════════════════════════
# SLIDE 1 – TITLE
# ═══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), prs.slide_width, Inches(0.15))
bar.fill.solid(); bar.fill.fore_color.rgb = PURPLE_1; bar.line.fill.background()

add_text(slide, Inches(1.5), Inches(1.5), Inches(10.5), Inches(1.2),
         "Alzheimer's Early Stage Prediction", TITLE_SIZE, PINK, bold=True, align=PP_ALIGN.CENTER)

add_text(slide, Inches(1.5), Inches(2.8), Inches(10.5), Inches(1),
         "Using Machine Learning", SUBTITLE_SIZE, PURPLE_1, bold=True, align=PP_ALIGN.CENTER)

add_text(slide, Inches(2), Inches(4.5), Inches(9.5), Inches(0.8),
         "BSc Computer Science – Final Year Project 2025–2026", CONTENT_SIZE, MID_GRAY, align=PP_ALIGN.CENTER)

add_text(slide, Inches(2), Inches(5.8), Inches(9.5), Inches(0.8),
         "CN (Normal)   |   MCI (Early Stage)   |   AD (Alzheimer's Disease)", CONTENT_SIZE, LIGHT_GRAY, align=PP_ALIGN.CENTER)

bar2 = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(7.35), prs.slide_width, Inches(0.15))
bar2.fill.solid(); bar2.fill.fore_color.rgb = PURPLE_1; bar2.line.fill.background()


# ═══════════════════════════════════════════════════════════════════
# SLIDE 2 – TABLE OF CONTENTS
# ═══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)
add_title_bar(slide, "Table of Contents")

col1 = [
    "1.  Abstract",
    "2.  Introduction",
    "3.  Objective of the Project",
    "4.  Scope of the Project",
    "5.  Literature Survey",
    "6.  Problem Statement",
    "7.  Proposed Methodology",
]
col2 = [
    "8.   System Specification",
    "9.   System Architecture Block Diagram",
    "10. Tools and Technologies Used",
    "11. Implementation Status",
    "12. System Design",
    "13. System Diagram",
    "14. Queries",
]

add_bullet_points(slide, Inches(0.6), Inches(1.5), Inches(6), Inches(5.5), col1)
add_bullet_points(slide, Inches(6.8), Inches(1.5), Inches(6), Inches(5.5), col2)


# ═══════════════════════════════════════════════════════════════════
# SLIDE 3 – ABSTRACT
# ═══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)
add_title_bar(slide, "1. Abstract")

add_bullet_points(slide, Inches(0.5), Inches(1.5), Inches(12.3), Inches(5.5), [
    "Alzheimer's disease is a progressive brain disorder affecting millions worldwide. Early detection is critical but current methods are expensive and require specialized expertise.",
    "This project presents an ML-based web application that predicts Alzheimer's stages (CN, MCI, AD) using clinical features like Age, MMSE, CDR, eTIV, nWBV, and ASF.",
    "Four algorithms are used — Logistic Regression, Random Forest, SVM, and XGBoost — with the best model auto-selected based on ROC-AUC score.",
    "The Streamlit web interface allows healthcare professionals to input patient data and receive instant predictions with confidence scores and clinical interpretation.",
], font_size=CONTENT_SIZE)


# ═══════════════════════════════════════════════════════════════════
# SLIDE 4 – INTRODUCTION
# ═══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)
add_title_bar(slide, "2. Introduction")

add_bullet_points(slide, Inches(0.5), Inches(1.5), Inches(12.3), Inches(5.5), [
    "Alzheimer's disease is the most common cause of dementia (60–80% of cases), affecting 55+ million people globally.",
    "Traditional diagnosis relies on expensive neuroimaging and specialist evaluations — inaccessible to many patients in rural areas.",
    "Machine learning can identify early warning signs from clinical data such as cognitive test scores and brain volume measurements.",
    "This project builds a Streamlit web tool for clinicians to enter patient details and get instant stage predictions with clinical notes.",
], font_size=CONTENT_SIZE)


# ═══════════════════════════════════════════════════════════════════
# SLIDE 5 – OBJECTIVE
# ═══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)
add_title_bar(slide, "3. Objective of the Project")

add_bullet_points(slide, Inches(0.5), Inches(1.5), Inches(12.3), Inches(5.5), [
    "To develop an ML model that classifies patients into CN, MCI, and AD stages.",
    "To compare Logistic Regression, Random Forest, SVM, and XGBoost and auto-select the best model.",
    "To build an interactive Streamlit web app for real-time prediction with confidence scores.",
    "To perform EDA and visualize feature distributions and correlations.",
    "To demonstrate how ML assists in early Alzheimer's detection for timely intervention.",
], font_size=CONTENT_SIZE)


# ═══════════════════════════════════════════════════════════════════
# SLIDE 6 – SCOPE
# ═══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)
add_title_bar(slide, "4. Scope of the Project")

add_bullet_points(slide, Inches(0.5), Inches(1.5), Inches(12.3), Inches(5.5), [
    "Supports 3-class classification (CN, MCI, AD) using 9 clinical features.",
    "Includes complete EDA module with interactive visualizations (pie charts, box plots, heatmaps).",
    "Provides model comparison with confusion matrices, ROC curves, and classification reports.",
    "Prediction includes stage, confidence score, probability distribution, and clinical notes.",
    "Designed as a research and educational clinical decision support tool.",
], font_size=CONTENT_SIZE)


# ═══════════════════════════════════════════════════════════════════
# SLIDE 7 – LITERATURE SURVEY
# ═══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)
add_title_bar(slide, "5. Literature Survey")

add_bullet_points(slide, Inches(0.5), Inches(1.5), Inches(12.3), Inches(5.5), [
    "Sperling et al. (2011) — Preclinical AD stages framework; MCI as intermediate stage.",
    "Marcus et al. (2007) — OASIS dataset with MRI features (eTIV, nWBV, ASF, CDR, MMSE).",
    "Battineni et al. (2020) — SVM achieves high accuracy; CDR and MMSE are strong predictors.",
    "Nanni et al. (2020) — Random Forest and XGBoost competitive with deep learning.",
    "Tanveer et al. (2020) — Review of 100+ studies on ML-based Alzheimer's diagnosis.",
], font_size=CONTENT_SIZE)


# ═══════════════════════════════════════════════════════════════════
# SLIDE 8 – PROBLEM STATEMENT
# ═══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)
add_title_bar(slide, "6. Problem Statement")

add_bullet_points(slide, Inches(0.5), Inches(1.5), Inches(12.3), Inches(5.5), [
    "Alzheimer's affects 55+ million people; early symptoms are dismissed as normal aging.",
    "Diagnosis requires expensive neuroimaging and specialist access — inaccessible for many.",
    "Need for an affordable, automated tool to predict AD stage from clinical data.",
    "MCI stage is critical to detect — patients can still slow progression with intervention.",
    "This project builds an ML prediction system with a simple web interface for clinicians.",
], font_size=CONTENT_SIZE)


# ═══════════════════════════════════════════════════════════════════
# SLIDE 9 – PROPOSED METHODOLOGY
# ═══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)
add_title_bar(slide, "7. Proposed Methodology")

add_bullet_points(slide, Inches(0.5), Inches(1.5), Inches(12.3), Inches(5.5), [
    "Step 1: Data Collection — 600 OASIS-inspired synthetic records (200 CN, 200 MCI, 200 AD).",
    "Step 2: Preprocessing — Drop NaN, encode Gender & Labels, StandardScaler, 80/20 split.",
    "Step 3: Model Training — LR, RF, SVM, XGBoost with 5-fold cross-validation.",
    "Step 4: Best Model Selection — Auto-select highest ROC-AUC; save as .pkl files.",
    "Step 5: Web Deployment — Streamlit app with Home, EDA, Predict, and Performance pages.",
], font_size=CONTENT_SIZE)


# ═══════════════════════════════════════════════════════════════════
# SLIDE 10 – SYSTEM SPECIFICATION
# ═══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)
add_title_bar(slide, "8. System Specification")

add_text(slide, Inches(0.6), Inches(1.5), Inches(5.5), Inches(0.6),
         "Hardware Requirements", SUBTITLE_SIZE, PURPLE_1, bold=True)
add_bullet_points(slide, Inches(0.6), Inches(2.2), Inches(5.5), Inches(4.5), [
    "Processor: Intel Core i3 or equivalent",
    "RAM: 4 GB minimum",
    "Hard Disk: 500 MB free space",
    "Display: 1366 x 768 resolution",
], font_size=Pt(24))

add_text(slide, Inches(7), Inches(1.5), Inches(5.5), Inches(0.6),
         "Software Requirements", SUBTITLE_SIZE, PURPLE_1, bold=True)
add_bullet_points(slide, Inches(7), Inches(2.2), Inches(5.5), Inches(4.5), [
    "OS: Windows 10/11, Linux, macOS",
    "Language: Python 3.9+",
    "Framework: Streamlit 1.32.0",
    "ML: Scikit-learn 1.4.1, XGBoost 2.0.3",
], font_size=Pt(24))


# ═══════════════════════════════════════════════════════════════════
# SLIDE 11 – SYSTEM ARCHITECTURE BLOCK DIAGRAM
# ═══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)
add_title_bar(slide, "9. System Architecture Block Diagram")

# Row 1 - Data
add_arch_box(slide, Inches(4.5), Inches(1.4), Inches(4.3), Inches(0.7),
             "Dataset (alzheimer_data.csv)", ACCENT_BLUE, LIGHT_GRAY, Pt(20))

add_text(slide, Inches(6.2), Inches(2.05), Inches(1), Inches(0.4), "▼", Pt(22), PURPLE_2, align=PP_ALIGN.CENTER)

# Row 2 - Preprocessing
add_arch_box(slide, Inches(3), Inches(2.4), Inches(7.3), Inches(0.7),
             "Preprocessing (Clean → Encode → Scale → Split 80/20)", ACCENT_BLUE, LIGHT_GRAY, Pt(20))

add_text(slide, Inches(6.2), Inches(3.05), Inches(1), Inches(0.4), "▼", Pt(22), PURPLE_2, align=PP_ALIGN.CENTER)

# Row 3 - Models
models = [("Logistic\nRegression", GREEN), ("Random\nForest", YELLOW), ("SVM", RED), ("XGBoost", PURPLE_1)]
for i, (name, clr) in enumerate(models):
    add_arch_box(slide, Inches(0.8 + i * 3.1), Inches(3.4), Inches(2.7), Inches(0.9), name, CARD_BG, clr, Pt(20))

add_text(slide, Inches(6.2), Inches(4.25), Inches(1), Inches(0.4), "▼", Pt(22), PURPLE_2, align=PP_ALIGN.CENTER)

# Row 4 - Best Model
add_arch_box(slide, Inches(3), Inches(4.6), Inches(7.3), Inches(0.7),
             "5-Fold CV + Evaluate → Best Model (Max ROC-AUC)", ACCENT_BLUE, LIGHT_GRAY, Pt(20))

add_text(slide, Inches(6.2), Inches(5.25), Inches(1), Inches(0.4), "▼", Pt(22), PURPLE_2, align=PP_ALIGN.CENTER)

# Row 5 - Streamlit pages
pages = ["Home", "EDA", "Predict", "Performance"]
for i, pg in enumerate(pages):
    add_arch_box(slide, Inches(0.8 + i * 3.1), Inches(5.6), Inches(2.7), Inches(0.7), pg, CARD_BG, PINK, Pt(20))

add_text(slide, Inches(6.2), Inches(6.25), Inches(1), Inches(0.4), "▼", Pt(22), PURPLE_2, align=PP_ALIGN.CENTER)

# Row 6 - End User
add_arch_box(slide, Inches(4), Inches(6.5), Inches(5.3), Inches(0.7),
             "End User (Doctor / Clinician / Researcher)", ACCENT_BLUE, LIGHT_GRAY, Pt(20))


# ═══════════════════════════════════════════════════════════════════
# SLIDE 12 – TOOLS AND TECHNOLOGIES
# ═══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)
add_title_bar(slide, "10. Tools and Technologies Used")

add_bullet_points(slide, Inches(0.4), Inches(1.5), Inches(6.2), Inches(5.5), [
    "Python 3.9+ — Core language",
    "Scikit-learn — ML algorithms & evaluation",
    "XGBoost — Gradient boosting classifier",
    "Streamlit — Web application framework",
    "Pandas & NumPy — Data processing",
], font_size=CONTENT_SIZE)

add_bullet_points(slide, Inches(6.8), Inches(1.5), Inches(6.2), Inches(5.5), [
    "Plotly — Interactive visualizations",
    "Matplotlib & Seaborn — Statistical plots",
    "Joblib — Model serialization (.pkl)",
    "VS Code — Development IDE",
    "Git — Version control",
], font_size=CONTENT_SIZE)


# ═══════════════════════════════════════════════════════════════════
# SLIDE 13 – IMPLEMENTATION STATUS
# ═══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)
add_title_bar(slide, "11. Implementation Status")

add_bullet_points(slide, Inches(0.5), Inches(1.5), Inches(12.3), Inches(5.5), [
    "Data Generation — generate_dataset.py creates 600 synthetic records.",
    "Preprocessing — data_preprocessing.py handles cleaning, encoding, and scaling.",
    "Model Training — train_model.py trains 4 models; saves best as best_model.pkl.",
    "Prediction — predict.py provides single-patient prediction with probabilities.",
    "Web App — app.py implements multi-page Streamlit application (all modules complete).",
], font_size=CONTENT_SIZE)


# ═══════════════════════════════════════════════════════════════════
# SLIDE 14 – SYSTEM DESIGN
# ═══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)
add_title_bar(slide, "12. System Design")

add_text(slide, Inches(0.6), Inches(1.4), Inches(12), Inches(0.6),
         "Module Architecture", SUBTITLE_SIZE, PURPLE_1, bold=True)

add_bullet_points(slide, Inches(0.5), Inches(2.1), Inches(12.3), Inches(3), [
    "generate_dataset.py — Generates 600 synthetic patient records",
    "data_preprocessing.py — Loads, cleans, encodes, scales, splits data",
    "train_model.py — Trains 4 ML models, evaluates, selects best",
    "predict.py — Loads model, provides single-patient prediction",
    "app.py — Streamlit web interface (Home, EDA, Predict, Performance)",
], font_size=Pt(24))

add_text(slide, Inches(0.6), Inches(5.3), Inches(12), Inches(0.6),
         "Data Flow", SUBTITLE_SIZE, PURPLE_1, bold=True)
add_text(slide, Inches(0.6), Inches(5.9), Inches(12), Inches(1),
         "CSV → Load & Clean → Encode & Scale → Train Models → Evaluate → Select Best → Save .pkl → Streamlit → User Prediction",
         Pt(24), LIGHT_GRAY)


# ═══════════════════════════════════════════════════════════════════
# SLIDE 15 – SYSTEM DIAGRAM (DFD Level 0)
# ═══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)
add_title_bar(slide, "13. System Diagram — DFD Level 0")

add_arch_box(slide, Inches(0.5), Inches(2.8), Inches(3), Inches(1.3),
             "Patient Data\n(Clinical Features)", ACCENT_BLUE, LIGHT_GRAY, Pt(22))

add_text(slide, Inches(3.5), Inches(3.15), Inches(1), Inches(0.5), "→", Pt(36), PURPLE_2, align=PP_ALIGN.CENTER)

add_arch_box(slide, Inches(4.2), Inches(2.2), Inches(5), Inches(2.8),
             "Alzheimer's Stage\nPrediction System\n\n(ML Models + Streamlit)", CARD_BG, PINK, Pt(24))

add_text(slide, Inches(9.2), Inches(2.5), Inches(1), Inches(0.5), "→", Pt(36), PURPLE_2, align=PP_ALIGN.CENTER)

add_arch_box(slide, Inches(10), Inches(2.0), Inches(3), Inches(1.3),
             "Prediction Result\n(CN / MCI / AD)", ACCENT_BLUE, GREEN, Pt(22))

add_text(slide, Inches(9.2), Inches(4.0), Inches(1), Inches(0.5), "→", Pt(36), PURPLE_2, align=PP_ALIGN.CENTER)

add_arch_box(slide, Inches(10), Inches(3.6), Inches(3), Inches(1.3),
             "EDA Reports &\nModel Performance", ACCENT_BLUE, YELLOW, Pt(22))

add_arch_box(slide, Inches(0.5), Inches(5.5), Inches(3), Inches(1.0),
             "Dataset (CSV)", ACCENT_BLUE, LIGHT_GRAY, Pt(22))

add_text(slide, Inches(3.5), Inches(5.5), Inches(1), Inches(0.5), "→", Pt(36), PURPLE_2, align=PP_ALIGN.CENTER)


# ═══════════════════════════════════════════════════════════════════
# SLIDE 16 – SYSTEM DIAGRAM (DFD Level 1)
# ═══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)
add_title_bar(slide, "13. System Diagram — DFD Level 1")

procs = [
    (Inches(0.3), Inches(1.5), "1.0 Load &\nClean Data"),
    (Inches(3.5), Inches(1.5), "2.0 Encode &\nScale Features"),
    (Inches(6.7), Inches(1.5), "3.0 Train Models\n(LR, RF, SVM, XGB)"),
    (Inches(10), Inches(1.5), "4.0 Evaluate\nModels"),
    (Inches(3.5), Inches(4.0), "5.0 Select Best\nModel (AUC)"),
    (Inches(6.7), Inches(4.0), "6.0 Save Model\n(.pkl files)"),
    (Inches(10), Inches(4.0), "7.0 Streamlit\nWeb App"),
]
for (l, t, txt) in procs:
    add_arch_box(slide, l, t, Inches(2.8), Inches(1.3), txt, CARD_BG, LIGHT_GRAY, Pt(18))

# Arrows top row
for i in range(3):
    add_text(slide, Inches(3.0 + i * 3.2), Inches(1.9), Inches(0.6), Inches(0.5), "→", Pt(32), PURPLE_2, align=PP_ALIGN.CENTER)

# Output pages
for i, txt in enumerate(["EDA & Insights", "Predict Stage", "Model Performance"]):
    add_arch_box(slide, Inches(1 + i * 4), Inches(6.0), Inches(3.3), Inches(0.9), txt, ACCENT_BLUE, PINK, Pt(20))


# ═══════════════════════════════════════════════════════════════════
# SLIDES 17–21 – QUERIES (5 categories)
# ═══════════════════════════════════════════════════════════════════
query_slides = [
    ("14. Queries — Data Loading", [
        'pd.read_csv("data/alzheimer_data.csv") — Load dataset',
        'df.isnull().sum(); df.dropna() — Check & remove missing values',
        'df.shape, df.dtypes — Dataset dimensions & data types',
        'df.describe().T.round(3) — Descriptive statistics',
        'df["Group"].value_counts() — Class distribution (CN, MCI, AD)',
    ]),
    ("14. Queries — Preprocessing", [
        'df["Gender"].map({"M":1, "F":0}) — Encode gender',
        'LabelEncoder(); le.transform(df["Group"]) — Encode labels',
        'StandardScaler(); scaler.fit_transform(X_train) — Scale features',
        'train_test_split(X, y, test_size=0.2, stratify=y) — Split data',
        'joblib.dump(scaler, "models/scaler.pkl") — Save scaler',
    ]),
    ("14. Queries — Model Training", [
        'LogisticRegression(max_iter=1000).fit(X_train, y_train)',
        'RandomForestClassifier(n_estimators=200).fit(X_train, y_train)',
        'SVC(probability=True).fit(X_train, y_train)',
        'XGBClassifier(n_estimators=200).fit(X_train, y_train)',
        'cross_val_score(model, X_train, y_train, cv=5) — 5-fold CV',
    ]),
    ("14. Queries — Evaluation", [
        'accuracy_score(y_test, y_pred) — Test accuracy',
        'confusion_matrix(y_test, y_pred) — Confusion matrix',
        'classification_report(y_test, y_pred) — Precision, Recall, F1',
        'roc_auc_score(y_test, y_proba, multi_class="ovr") — ROC-AUC',
        'joblib.dump(best_model, "models/best_model.pkl") — Save model',
    ]),
    ("14. Queries — Prediction", [
        'joblib.load("models/best_model.pkl") — Load saved model',
        'scaler.transform(np.array(patient).reshape(1,-1)) — Prepare input',
        'model.predict(X_input)[0] — Predict stage (CN/MCI/AD)',
        'model.predict_proba(X_input)[0] — Class probabilities',
        'predict_single({...}) — Full prediction with clinical notes',
    ]),
]

for title, queries in query_slides:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide)
    add_title_bar(slide, title)
    add_bullet_points(slide, Inches(0.5), Inches(1.5), Inches(12.3), Inches(5.5), queries, font_size=Pt(24))


# ═══════════════════════════════════════════════════════════════════
# SLIDE 22 – THANK YOU
# ═══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), prs.slide_width, Inches(0.15))
bar.fill.solid(); bar.fill.fore_color.rgb = PURPLE_1; bar.line.fill.background()

add_text(slide, Inches(1.5), Inches(2.0), Inches(10.5), Inches(1.5),
         "Thank You!", TITLE_SIZE, PINK, bold=True, align=PP_ALIGN.CENTER)

add_text(slide, Inches(2), Inches(3.5), Inches(9.5), Inches(1),
         "Alzheimer's Early Stage Prediction Using Machine Learning", SUBTITLE_SIZE, PURPLE_1, bold=True, align=PP_ALIGN.CENTER)

add_text(slide, Inches(2), Inches(4.8), Inches(9.5), Inches(0.8),
         "BSc Computer Science – Final Year Project 2025–2026", CONTENT_SIZE, MID_GRAY, align=PP_ALIGN.CENTER)

add_text(slide, Inches(3), Inches(6.0), Inches(7.5), Inches(0.8),
         "Questions & Discussion", SUBTITLE_SIZE, LIGHT_GRAY, align=PP_ALIGN.CENTER)

bar2 = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(7.35), prs.slide_width, Inches(0.15))
bar2.fill.solid(); bar2.fill.fore_color.rgb = PURPLE_1; bar2.line.fill.background()


# ── SAVE ──
output = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Alzheimers_PPT.pptx")
prs.save(output)
print(f"Presentation saved: {output}")
print(f"Total slides: {len(prs.slides)}")
print("Font: Times New Roman | Title: 44pt | Subtitle: 40pt | Content: 28pt")
