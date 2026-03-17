"""
Alzheimer's Early Stage Prediction – Streamlit Web Application
Multi-page app: Home | EDA | Predict | Model Performance
"""

import os
import sys
import warnings
warnings.filterwarnings("ignore")

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import joblib
from sklearn.metrics import (
    confusion_matrix, roc_curve, roc_auc_score,
    classification_report, accuracy_score
)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from src.data_preprocessing import preprocess, load_data, encode_gender

# ─── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Alzheimer's Stage Predictor",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Custom CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
    color: white;
}
[data-testid="stSidebar"] .css-1d391kg { color: white; }
[data-testid="stSidebar"] label, [data-testid="stSidebar"] p,
[data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 { color: white !important; }
[data-testid="stSidebar"] [data-testid="stRadio"] label { color: white !important; }

/* Main background */
.main { background: #0a0a1a; }

/* Metric cards */
.metric-card {
    background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
    border: 1px solid rgba(100, 120, 255, 0.25);
    border-radius: 16px;
    padding: 24px;
    text-align: center;
    margin-bottom: 12px;
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}
.metric-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 30px rgba(100, 120, 255, 0.3);
}
.metric-card h2 { font-size: 2.2rem; font-weight: 800; margin: 0; }
.metric-card p  { font-size: 0.85rem; color: #aaa; margin: 4px 0 0 0; }

/* Stage badge */
.badge-cn  { background: linear-gradient(90deg,#00b09b,#96c93d); color:#fff; padding:6px 14px; border-radius:20px; font-weight:700; font-size:1.1rem; }
.badge-mci { background: linear-gradient(90deg,#f7971e,#ffd200); color:#111; padding:6px 14px; border-radius:20px; font-weight:700; font-size:1.1rem; }
.badge-ad  { background: linear-gradient(90deg,#cb2d3e,#ef473a); color:#fff; padding:6px 14px; border-radius:20px; font-weight:700; font-size:1.1rem; }

/* Section header */
.section-header {
    font-size: 1.8rem;
    font-weight: 700;
    background: linear-gradient(90deg, #a18cd1, #fbc2eb);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 20px;
}

/* Info box */
.info-box {
    background: rgba(100,120,255,0.08);
    border-left: 4px solid #6478ff;
    border-radius: 8px;
    padding: 14px 18px;
    margin: 10px 0;
    color: #ccc;
}

/* Prediction result box */
.result-box {
    background: linear-gradient(135deg, #1a1a2e, #16213e);
    border: 1px solid #6478ff;
    border-radius: 16px;
    padding: 30px;
    text-align: center;
    margin: 20px 0;
}

/* Streamlit defaults override */
h1, h2, h3, h4 { color: #e0e0ff !important; }
p, li          { color: #c0c0d0;  }
.stMarkdown    { color: #c0c0d0;  }

/* Plotly dark fix */
.js-plotly-plot .plotly { background: transparent !important; }
</style>
""", unsafe_allow_html=True)


# ─── Helpers ──────────────────────────────────────────────────────────────────
@st.cache_data
def get_raw_data():
    return pd.read_csv("data/alzheimer_data.csv")


@st.cache_resource
def get_model_and_scaler():
    model  = joblib.load("models/best_model.pkl")
    scaler = joblib.load("models/scaler.pkl")
    return model, scaler


@st.cache_resource
def get_all_results():
    return joblib.load("models/all_results.pkl")


@st.cache_data
def get_processed_splits():
    return preprocess()


CLASS_NAMES  = ["CN", "MCI", "AD"]
CLASS_LABELS = {"CN": "Cognitively Normal", "MCI": "Mild Cognitive Impairment", "AD": "Alzheimer's Disease"}
CLASS_COLORS = {"CN": "#00b09b", "MCI": "#f7971e", "AD": "#cb2d3e"}

# ─── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🧠 Alzheimer's\nPredictor", unsafe_allow_html=False)
    st.markdown("---")
    page = st.radio(
        "Navigate",
        ["🏠 Home", "📊 EDA & Insights", "🧠 Predict Stage", "📈 Model Performance"],
        label_visibility="collapsed"
    )
    st.markdown("---")
    st.markdown("""
**Stages Detected**
- 🟢 **CN** – Cognitively Normal  
- 🟡 **MCI** – Mild Cognitive Impairment  
- 🔴 **AD** – Alzheimer's Disease  
""")
    st.markdown("---")
    st.caption("BSc CS Final Year Project | Alzheimer's Early Detection · 2026")

# ══════════════════════════════════════════════════════════════════════════════
# PAGE 1 – HOME
# ══════════════════════════════════════════════════════════════════════════════
if page == "🏠 Home":
    st.markdown("""
    <div style='text-align:center; padding: 40px 0 20px 0;'>
        <h1 style='font-size:3rem; font-weight:800; background:linear-gradient(90deg,#a18cd1,#fbc2eb);
                   -webkit-background-clip:text; -webkit-text-fill-color:transparent;'>
            🧠 Alzheimer's Early Stage Predictor
        </h1>
        <p style='font-size:1.15rem; color:#aaa; max-width:680px; margin:auto;'>
            An AI-powered clinical decision support tool that identifies
            <b style='color:#c8a0f5;'>Cognitively Normal</b>,
            <b style='color:#ffd200;'>MCI</b>, and
            <b style='color:#ef473a;'>Alzheimer's Disease</b>
            stages from patient data.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # ── Stage cards ──
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("""
        <div class='metric-card'>
            <h2 style='color:#00b09b;'>CN</h2>
            <h3 style='color:#e0e0ff;'>Cognitively Normal</h3>
            <p>No memory problems; brain volumes and cognitive scores within healthy ranges. CDR = 0.</p>
        </div>""", unsafe_allow_html=True)
    with c2:
        st.markdown("""
        <div class='metric-card'>
            <h2 style='color:#ffd200;'>MCI</h2>
            <h3 style='color:#e0e0ff;'>Mild Cognitive Impairment</h3>
            <p>Noticeable memory decline but daily function preserved. CDR ≈ 0.5–1.0. High conversion risk.</p>
        </div>""", unsafe_allow_html=True)
    with c3:
        st.markdown("""
        <div class='metric-card'>
            <h2 style='color:#ef473a;'>AD</h2>
            <h3 style='color:#e0e0ff;'>Alzheimer's Disease</h3>
            <p>Significant cognitive decline, reduced brain volume, MMSE below 24. CDR ≥ 1.0.</p>
        </div>""", unsafe_allow_html=True)

    st.markdown("---")

    # ── Features description ──
    st.markdown("<div class='section-header'>📋 Clinical Features Used</div>", unsafe_allow_html=True)
    feat_data = {
        "Feature": ["Age", "Gender", "Education (yrs)", "SES", "MMSE", "CDR", "eTIV", "nWBV", "ASF"],
        "Description": [
            "Patient age in years",
            "Male / Female",
            "Years of formal education",
            "Socioeconomic status (1=highest, 5=lowest)",
            "Mini-Mental State Exam score (0–30; lower = worse)",
            "Clinical Dementia Rating (0=normal, 0.5=mild, 1–3=dementia)",
            "Estimated Total Intracranial Volume (cm³)",
            "Normalized Whole Brain Volume (ratio)",
            "Atlas Scaling Factor (MRI normalization)",
        ],
        "Key Insight": [
            "Older age → higher risk",
            "Women show higher prevalence",
            "Higher education may delay onset",
            "Lower SES → higher risk",
            "< 24 suggests cognitive impairment",
            "CDR > 0 is a red flag",
            "Decreases with brain atrophy",
            "Decreases as disease progresses",
            "Compensates for head size",
        ],
    }
    st.dataframe(pd.DataFrame(feat_data), use_container_width=True, hide_index=True)

    st.markdown("---")
    st.markdown("""
    <div class='info-box'>
        💡 <b>How to use this app:</b><br>
        Navigate using the sidebar. Head to <b>🧠 Predict Stage</b> to enter patient details and receive
        an instant prediction, or explore <b>📊 EDA & Insights</b> to understand data patterns.
    </div>
    """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# PAGE 2 – EDA
# ══════════════════════════════════════════════════════════════════════════════
elif page == "📊 EDA & Insights":
    st.markdown("<div class='section-header'>📊 Exploratory Data Analysis</div>", unsafe_allow_html=True)

    df = get_raw_data()
    df_display = df.copy()

    # ── Dataset overview ──
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Patients", len(df))
    c2.metric("CN (Normal)",    int((df.Group == "CN").sum()))
    c3.metric("MCI (Early)",    int((df.Group == "MCI").sum()))
    c4.metric("AD (Disease)",   int((df.Group == "AD").sum()))

    with st.expander("🔍 View Raw Dataset", expanded=False):
        st.dataframe(df_display, use_container_width=True)
    with st.expander("📐 Descriptive Statistics", expanded=False):
        st.dataframe(df.describe().T.round(3), use_container_width=True)

    st.markdown("---")

    # ── Class distribution ──
    col_left, col_right = st.columns(2)
    with col_left:
        st.subheader("Class Distribution")
        counts = df["Group"].value_counts().reset_index()
        counts.columns = ["Group", "Count"]
        counts["Color"] = counts["Group"].map(CLASS_COLORS)
        fig = px.pie(
            counts, values="Count", names="Group",
            color="Group", color_discrete_map=CLASS_COLORS,
            hole=0.45, template="plotly_dark"
        )
        fig.update_traces(textposition="outside", textinfo="percent+label",
                          textfont_size=14)
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            showlegend=True, margin=dict(t=10, b=10, l=10, r=10),
            font=dict(color="white"),
        )
        st.plotly_chart(fig, use_container_width=True)

    with col_right:
        st.subheader("Age Distribution by Group")
        fig2 = px.box(
            df, x="Group", y="Age", color="Group",
            color_discrete_map=CLASS_COLORS, template="plotly_dark",
            category_orders={"Group": CLASS_NAMES},
        )
        fig2.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="white"), showlegend=False,
            margin=dict(t=10, b=10, l=10, r=10),
        )
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown("---")

    # ── MMSE & CDR ──
    col_a, col_b = st.columns(2)
    with col_a:
        st.subheader("MMSE Score Distribution")
        fig3 = px.histogram(
            df, x="MMSE", color="Group", barmode="overlay",
            color_discrete_map=CLASS_COLORS,
            template="plotly_dark", opacity=0.75,
            category_orders={"Group": CLASS_NAMES},
        )
        fig3.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="white"), margin=dict(t=10, b=10, l=10, r=10),
        )
        st.plotly_chart(fig3, use_container_width=True)

    with col_b:
        st.subheader("CDR Rating by Group")
        cdr_counts = df.groupby(["Group","CDR"]).size().reset_index(name="Count")
        fig4 = px.bar(
            cdr_counts, x="CDR", y="Count", color="Group",
            barmode="group", color_discrete_map=CLASS_COLORS,
            template="plotly_dark",
            category_orders={"Group": CLASS_NAMES},
        )
        fig4.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="white"), margin=dict(t=10, b=10, l=10, r=10),
        )
        st.plotly_chart(fig4, use_container_width=True)

    st.markdown("---")

    # ── Brain volumes ──
    st.subheader("Brain Volume vs MMSE (coloured by stage)")
    fig5 = px.scatter(
        df, x="nWBV", y="MMSE", color="Group",
        size="eTIV", hover_data=["Age", "CDR"],
        color_discrete_map=CLASS_COLORS, template="plotly_dark",
        labels={"nWBV": "Normalized Whole Brain Volume", "MMSE": "MMSE Score"},
        category_orders={"Group": CLASS_NAMES},
        size_max=18, opacity=0.8,
    )
    fig5.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white"), height=450,
    )
    st.plotly_chart(fig5, use_container_width=True)

    # ── Correlation heatmap ──
    st.subheader("Feature Correlation Heatmap")
    df_num = df.copy()
    df_num["Gender"] = df_num["Gender"].map({"M": 1, "F": 0})
    df_num["Group"]  = df_num["Group"].map({"CN": 0, "MCI": 1, "AD": 2})
    corr = df_num.corr().round(2)

    fig6 = go.Figure(data=go.Heatmap(
        z=corr.values, x=corr.columns.tolist(), y=corr.columns.tolist(),
        colorscale="RdBu", zmid=0, text=corr.values,
        texttemplate="%{text}", textfont={"size": 11},
        hoverongaps=False,
    ))
    fig6.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white"), height=500,
        margin=dict(t=10, b=10, l=10, r=10),
    )
    st.plotly_chart(fig6, use_container_width=True)

# ══════════════════════════════════════════════════════════════════════════════
# PAGE 3 – PREDICT
# ══════════════════════════════════════════════════════════════════════════════
elif page == "🧠 Predict Stage":
    st.markdown("<div class='section-header'>🧠 Predict Alzheimer's Stage</div>", unsafe_allow_html=True)
    st.markdown("""
    <div class='info-box'>
        Fill in the patient's clinical and demographic details below, then click <b>Predict</b>.
        The model will classify the patient into <b>CN</b>, <b>MCI</b>, or <b>AD</b>.
    </div>""", unsafe_allow_html=True)

    st.markdown("---")

    with st.form("predict_form"):
        st.subheader("🧍 Demographic Information")
        d1, d2, d3, d4 = st.columns(4)
        age       = d1.number_input("Age",             min_value=50,  max_value=100, value=72,    step=1)
        gender    = d2.selectbox("Gender",             ["M", "F"])
        education = d3.number_input("Education (yrs)", min_value=0,   max_value=25,  value=14,    step=1)
        ses       = d4.selectbox("SES (1=best, 5=worst)", [1, 2, 3, 4, 5], index=1)

        st.subheader("🧪 Cognitive Assessment")
        c1, c2 = st.columns(2)
        mmse = c1.slider("MMSE Score (0–30)", min_value=0, max_value=30, value=26,
                         help="Mini-Mental State Exam: 24–30 normal, <24 cognitive impairment")
        cdr  = c2.selectbox("CDR (Clinical Dementia Rating)",
                            [0.0, 0.5, 1.0, 2.0, 3.0],
                            help="0=Normal, 0.5=Mild, 1=Moderate, 2=Severe, 3=Very Severe")

        st.subheader("🔬 Brain MRI Measurements")
        m1, m2, m3 = st.columns(3)
        etiv = m1.number_input("eTIV (cm³)",  min_value=900.0,  max_value=2100.0, value=1450.0, step=10.0)
        nwbv = m2.number_input("nWBV (ratio)",min_value=0.50,   max_value=0.95,   value=0.73,  step=0.001, format="%.4f")
        asf  = m3.number_input("ASF",          min_value=0.80,   max_value=1.80,   value=1.22,  step=0.01,  format="%.4f")

        submitted = st.form_submit_button("🔍 Predict Stage", use_container_width=True, type="primary")

    if submitted:
        model, scaler = get_model_and_scaler()
        gender_enc = 1 if gender == "M" else 0
        row = np.array([[age, gender_enc, education, ses, mmse, cdr, etiv, nwbv, asf]])
        row_scaled = scaler.transform(row)
        pred_idx   = model.predict(row_scaled)[0]
        proba      = model.predict_proba(row_scaled)[0]
        stage      = CLASS_NAMES[pred_idx]
        confidence = proba[pred_idx]

        badge_cls = {"CN": "badge-cn", "MCI": "badge-mci", "AD": "badge-ad"}[stage]
        st.markdown(f"""
        <div class='result-box'>
            <p style='font-size:1rem; color:#aaa; margin-bottom:8px;'>Predicted Stage</p>
            <span class='{badge_cls}'>{stage} — {CLASS_LABELS[stage]}</span>
            <p style='font-size:2.5rem; font-weight:800; color:#fff; margin-top:16px;'>
                {confidence:.1%} confidence
            </p>
        </div>
        """, unsafe_allow_html=True)

        # ── Probability bar chart ──
        st.subheader("Class Probabilities")
        prob_df = pd.DataFrame({"Stage": CLASS_NAMES, "Probability": proba,
                                "Label": [CLASS_LABELS[c] for c in CLASS_NAMES]})
        fig_prob = px.bar(
            prob_df, x="Stage", y="Probability", color="Stage",
            color_discrete_map=CLASS_COLORS, template="plotly_dark",
            text=prob_df["Probability"].map("{:.1%}".format),
            range_y=[0, 1],
        )
        fig_prob.update_traces(textposition="outside", textfont_size=14)
        fig_prob.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="white"), showlegend=False,
            margin=dict(t=10, b=10, l=10, r=10), height=350,
        )
        st.plotly_chart(fig_prob, use_container_width=True)

        # ── Clinical notes ──
        st.subheader("🩺 Clinical Interpretation")
        notes = {
            "CN":  "✅ The patient's profile appears within **normal cognitive range**. "
                   "Routine monitoring is still recommended, especially if the patient has risk factors like family history.",
            "MCI": "⚠️ The patient shows signs of **Mild Cognitive Impairment**. "
                   "This is an early-warning stage. Lifestyle interventions, cognitive training, "
                   "and regular follow-up assessments are strongly advised.",
            "AD":  "🔴 The patient's profile is consistent with **Alzheimer's Disease**. "
                   "Immediate referral to a specialist is recommended for confirmatory diagnosis, "
                   "treatment planning, and caregiver support.",
        }
        st.info(notes[stage])
        st.caption("⚠️ This prediction is for research and educational purposes only. "
                   "Always consult a qualified medical professional for clinical decisions.")

# ══════════════════════════════════════════════════════════════════════════════
# PAGE 4 – MODEL PERFORMANCE
# ══════════════════════════════════════════════════════════════════════════════
elif page == "📈 Model Performance":
    st.markdown("<div class='section-header'>📈 Model Performance</div>", unsafe_allow_html=True)

    results = get_all_results()
    X_train, X_test, y_train, y_test, scaler, le = get_processed_splits()

    # ── Summary table ──
    st.subheader("Model Comparison")
    summary = []
    for name, r in results.items():
        summary.append({
            "Model": name,
            "CV Accuracy":  f"{r['cv_mean']:.4f} ± {r['cv_std']:.4f}",
            "Test Accuracy": f"{r['accuracy']:.4f}",
            "ROC-AUC":      f"{r['auc']:.4f}",
        })
    best_auc_model = max(results, key=lambda n: results[n]["auc"])
    st.dataframe(
        pd.DataFrame(summary).set_index("Model").style
          .applymap(lambda _: "", subset=pd.IndexSlice[best_auc_model, :]),
        use_container_width=True
    )
    st.success(f"🏆 Best Model: **{best_auc_model}** (ROC-AUC = {results[best_auc_model]['auc']:.4f})")

    st.markdown("---")

    # ── Select model to inspect ──
    selected = st.selectbox("Select model to inspect", list(results.keys()))
    res = results[selected]

    col1, col2, col3 = st.columns(3)
    col1.metric("Test Accuracy", f"{res['accuracy']:.2%}")
    col2.metric("ROC-AUC",      f"{res['auc']:.4f}")
    col3.metric("CV Accuracy",  f"{res['cv_mean']:.2%} ± {res['cv_std']:.2%}")

    st.markdown("---")

    left, right = st.columns(2)

    # ── Confusion matrix ──
    with left:
        st.subheader("Confusion Matrix")
        cm = res["cm"]
        fig_cm = go.Figure(data=go.Heatmap(
            z=cm, x=CLASS_NAMES, y=CLASS_NAMES,
            colorscale="Blues", text=cm,
            texttemplate="%{text}", textfont={"size": 18},
            hoverongaps=False,
        ))
        fig_cm.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="white"),
            xaxis_title="Predicted", yaxis_title="Actual",
            margin=dict(t=10, b=10, l=10, r=10), height=380,
        )
        st.plotly_chart(fig_cm, use_container_width=True)

    # ── ROC curves ──
    with right:
        st.subheader("ROC Curves (One-vs-Rest)")
        model = res["model"]
        y_proba = model.predict_proba(X_test)
        fig_roc = go.Figure()
        for i, cls in enumerate(CLASS_NAMES):
            y_bin = (y_test == i).astype(int)
            fpr, tpr, _ = roc_curve(y_bin, y_proba[:, i])
            auc_i = roc_auc_score(y_bin, y_proba[:, i])
            fig_roc.add_trace(go.Scatter(
                x=fpr, y=tpr,
                name=f"{cls} (AUC={auc_i:.3f})",
                line=dict(color=CLASS_COLORS[cls], width=2.5),
            ))
        fig_roc.add_trace(go.Scatter(
            x=[0,1], y=[0,1], name="Random Classifier",
            line=dict(dash="dash", color="gray", width=1),
        ))
        fig_roc.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="white"),
            xaxis_title="False Positive Rate",
            yaxis_title="True Positive Rate",
            legend=dict(orientation="h", yanchor="bottom", y=-0.4),
            margin=dict(t=10, b=10, l=10, r=10), height=380,
        )
        st.plotly_chart(fig_roc, use_container_width=True)

    # ── Classification report ──
    st.subheader("Classification Report")
    report_lines = res["report"].strip().split("\n")
    st.code(res["report"], language=None)

    # ── Bar chart of accuracies ──
    st.markdown("---")
    st.subheader("Accuracy Comparison")
    acc_df = pd.DataFrame([
        {"Model": n, "Accuracy": r["accuracy"], "AUC": r["auc"]}
        for n, r in results.items()
    ])
    fig_acc = px.bar(
        acc_df.melt(id_vars="Model", value_vars=["Accuracy", "AUC"]),
        x="Model", y="value", color="variable", barmode="group",
        template="plotly_dark",
        color_discrete_map={"Accuracy": "#6478ff", "AUC": "#a18cd1"},
        labels={"value": "Score", "variable": "Metric"},
        range_y=[0, 1],
    )
    fig_acc.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white"), height=380,
        margin=dict(t=10, b=10, l=10, r=10),
    )
    st.plotly_chart(fig_acc, use_container_width=True)
