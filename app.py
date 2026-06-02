import streamlit as st
import pandas as pd
import joblib
import plotly.graph_objects as go
from fpdf import FPDF
from datetime import datetime
import matplotlib.pyplot as plt
import os

# =========================================
# LOAD MODEL
# =========================================
model, features = joblib.load("pcos_catboost_model.pkl")

# =========================================
# PAGE CONFIG
# =========================================
st.set_page_config(
    page_title="PCOS Prediction System",
    page_icon="🩺",
    layout="centered"
)

# =========================================
# CUSTOM CSS
# =========================================
st.markdown("""
<style>

body {
    background-color: #f5f7fb;
}

.main {
    background-color: #f5f7fb;
}

.title {
    text-align:center;
    font-size:42px;
    font-weight:bold;
    color:#e91e63;
}

.subtitle {
    text-align:center;
    color:#6b7280;
    margin-bottom:25px;
    font-size:18px;
}

.result-box {
    padding:25px;
    border-radius:18px;
    text-align:center;
    font-size:30px;
    font-weight:bold;
    color:white;
    margin-top:20px;
    box-shadow:0px 4px 15px rgba(0,0,0,0.2);
}

.low {
    background:linear-gradient(135deg,#00b09b,#96c93d);
}

.mid {
    background:linear-gradient(135deg,#f7971e,#ffd200);
}

.high {
    background:linear-gradient(135deg,#ff416c,#ff4b2b);
}

.stButton>button {
    width:100%;
    background:#e91e63;
    color:white;
    border:none;
    border-radius:12px;
    height:52px;
    font-size:18px;
    font-weight:bold;
}

.stDownloadButton>button {
    width:100%;
    background:#2563eb;
    color:white;
    border:none;
    border-radius:12px;
    height:50px;
    font-size:17px;
    font-weight:bold;
}

</style>
""", unsafe_allow_html=True)

# =========================================
# TITLE
# =========================================
st.markdown(
    '<div class="title">🩺 PCOS Prediction System</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">AI Powered PCOS Risk Prediction & Health Report</div>',
    unsafe_allow_html=True
)

# =========================================
# PATIENT INFORMATION
# =========================================
st.subheader("👩 Patient Information")

age = st.number_input(
    "Age (years)",
    10,
    60,
    20
)

weight = st.number_input(
    "Weight (Kg)",
    30.0,
    150.0,
    55.0
)

bmi = st.number_input(
    "BMI",
    10.0,
    50.0,
    22.0
)

cycle_length = st.number_input(
    "Cycle Length (days)",
    15,
    45,
    28
)

hair_growth = st.selectbox(
    "Hair Growth",
    ["No", "Yes"]
)

skin_darkening = st.selectbox(
    "Skin Darkening",
    ["No", "Yes"]
)

weight_gain = st.selectbox(
    "Weight Gain",
    ["No", "Yes"]
)

fast_food = st.selectbox(
    "Fast Food Consumption",
    ["No", "Yes"]
)

exercise = st.selectbox(
    "Regular Exercise",
    ["No", "Yes"]
)

# =========================================
# PREDICTION BUTTON
# =========================================
if st.button("Predict PCOS Risk"):

    # -------------------------------------
    # Convert Yes/No
    # -------------------------------------
    hair_growth_value = 1 if hair_growth == "Yes" else 0
    skin_darkening_value = 1 if skin_darkening == "Yes" else 0
    weight_gain_value = 1 if weight_gain == "Yes" else 0
    fast_food_value = 1 if fast_food == "Yes" else 0
    exercise_value = 1 if exercise == "Yes" else 0

    # -------------------------------------
    # Input Data
    # -------------------------------------
    input_data = pd.DataFrame([{
        "Age (yrs)": age,
        "Weight (Kg)": weight,
        "BMI": bmi,
        "Cycle length(days)": cycle_length,
        "hair growth(Y/N)": hair_growth_value,
        "Skin darkening (Y/N)": skin_darkening_value,
        "Weight gain(Y/N)": weight_gain_value,
        "Fast food (Y/N)": fast_food_value,
        "Reg.Exercise(Y/N)": exercise_value
    }])

    input_data = input_data.reindex(
        columns=features,
        fill_value=0
    )

    # -------------------------------------
    # Prediction
    # -------------------------------------
    prediction = model.predict(input_data)[0]

    probability = model.predict_proba(input_data)[0][1]

    risk_percent = round(probability * 100, 2)

    # =====================================
    # RISK CATEGORY
    # =====================================
    if risk_percent < 30:

        risk = "LOW RISK"
        css_class = "low"

        advice = """
- Maintain balanced diet
- Continue regular exercise
- Drink enough water
- Sleep 7-8 hours daily
- Avoid excessive junk food
"""

    elif risk_percent < 70:

        risk = "MID RISK"
        css_class = "mid"

        advice = """
- Reduce sugar and fast food intake
- Start daily walking or yoga
- Track menstrual cycle regularly
- Maintain healthy body weight
- Consult a gynecologist if symptoms continue
"""

    else:

        risk = "HIGH RISK"
        css_class = "high"

        advice = """
- Consult a doctor immediately
- Avoid processed and oily foods
- Follow regular exercise routine
- Monitor hormonal symptoms carefully
- Maintain stress-free lifestyle
- Follow medical advice and health checkups
"""

    # =====================================
    # GAUGE CHART
    # =====================================
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=risk_percent,
        title={'text': "PCOS Risk Level"},
        gauge={
            'axis': {'range': [0, 100]},
            'bar': {'color': "darkblue"},
            'steps': [
                {'range': [0, 30], 'color': "green"},
                {'range': [30, 70], 'color': "yellow"},
                {'range': [70, 100], 'color': "red"}
            ]
        }
    ))

    fig.update_layout(height=400)

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # =====================================
    # RESULT BOX
    # =====================================
    st.markdown(
        f"""
        <div class="result-box {css_class}">
            {risk}<br>
            {risk_percent}% Probability
        </div>
        """,
        unsafe_allow_html=True
    )

    st.success("Prediction Completed Successfully")

    # =====================================
    # CREATE GRAPH FOR PDF
    # =====================================
    plt.figure(figsize=(5, 3))

    categories = ['Low', 'Mid', 'High']

    values = [
        max(0, 30 - risk_percent),
        max(0, 70 - abs(risk_percent - 50)),
        risk_percent
    ]

    colors = ['green', 'yellow', 'red']

    plt.bar(categories, values, color=colors)

    plt.title("PCOS Risk Analysis")
    plt.ylabel("Risk Level")

    graph_path = "risk_graph.png"

    plt.savefig(
        graph_path,
        bbox_inches='tight'
    )

    plt.close()

    # =====================================
    # PDF REPORT
    # =====================================
    pdf = FPDF()

    pdf.add_page()

    # Background
    pdf.set_fill_color(245, 247, 251)
    pdf.rect(0, 0, 210, 297, 'F')

    # Header
    pdf.set_font("Arial", "B", 24)

    pdf.set_text_color(233, 30, 99)

    pdf.cell(
        200,
        15,
        "PCOS PREDICTION REPORT",
        ln=True,
        align="C"
    )

    # Date
    pdf.set_font("Arial", "", 12)

    pdf.set_text_color(80, 80, 80)

    pdf.cell(
        200,
        10,
        f"Report Generated On: {datetime.now().strftime('%d-%m-%Y')}",
        ln=True,
        align="C"
    )

    pdf.ln(10)

    # =====================================
    # PATIENT DETAILS SECTION
    # =====================================
    pdf.set_fill_color(233, 30, 99)

    pdf.set_text_color(255, 255, 255)

    pdf.set_font("Arial", "B", 16)

    pdf.cell(
        190,
        10,
        "Patient Information",
        ln=True,
        fill=True
    )

    pdf.set_font("Arial", "", 13)

    pdf.set_text_color(0, 0, 0)

    pdf.cell(190, 10, f"Age: {age} years", ln=True)
    pdf.cell(190, 10, f"Weight: {weight} Kg", ln=True)
    pdf.cell(190, 10, f"BMI: {bmi}", ln=True)
    pdf.cell(190, 10, f"Cycle Length: {cycle_length} days", ln=True)
    pdf.cell(190, 10, f"Hair Growth: {hair_growth}", ln=True)
    pdf.cell(190, 10, f"Skin Darkening: {skin_darkening}", ln=True)
    pdf.cell(190, 10, f"Weight Gain: {weight_gain}", ln=True)
    pdf.cell(190, 10, f"Fast Food Intake: {fast_food}", ln=True)
    pdf.cell(190, 10, f"Regular Exercise: {exercise}", ln=True)

    pdf.ln(5)

    # =====================================
    # PREDICTION RESULT SECTION
    # =====================================
    pdf.set_fill_color(33, 150, 243)

    pdf.set_text_color(255, 255, 255)

    pdf.set_font("Arial", "B", 16)

    pdf.cell(
        190,
        10,
        "Prediction Result",
        ln=True,
        fill=True
    )

    pdf.ln(5)

    pdf.set_text_color(0, 0, 0)

    pdf.set_font("Arial", "B", 18)

    pdf.cell(
        190,
        12,
        f"Risk Category: {risk}",
        ln=True
    )

    pdf.set_font("Arial", "", 15)

    pdf.cell(
        190,
        10,
        f"Risk Probability: {risk_percent}%",
        ln=True
    )

    pdf.ln(8)

    # =====================================
    # GRAPH IMAGE
    # =====================================
    pdf.image(
        graph_path,
        x=40,
        w=120
    )

    pdf.ln(85)

    # =====================================
    # PRECAUTIONS SECTION
    # =====================================
    pdf.set_fill_color(76, 175, 80)

    pdf.set_text_color(255, 255, 255)

    pdf.set_font("Arial", "B", 16)

    pdf.cell(
        190,
        10,
        "Recommended Precautions",
        ln=True,
        fill=True
    )

    pdf.ln(5)

    pdf.set_text_color(0, 0, 0)

    pdf.set_font("Arial", "", 13)

    pdf.multi_cell(
        0,
        10,
        advice
    )

    pdf.ln(8)

    # =====================================
    # DISCLAIMER
    # =====================================
    pdf.set_text_color(120, 120, 120)

    pdf.set_font("Arial", "I", 11)

    pdf.multi_cell(
        0,
        8,
        "Disclaimer: This AI prediction system is for educational and preliminary analysis purposes only. Please consult a certified medical professional for proper diagnosis and treatment."
    )

    # =====================================
    # SAVE PDF
    # =====================================
    pdf_file = "PCOS_Professional_Report.pdf"

    pdf.output(pdf_file)

    # =====================================
    # DOWNLOAD BUTTON
    # =====================================
    with open(pdf_file, "rb") as file:

        st.download_button(
            label="📄 Download Professional Prediction Report",
            data=file,
            file_name="PCOS_Professional_Report.pdf",
            mime="application/pdf"
        )

    # =====================================
    # CLEANUP
    # =====================================
    if os.path.exists(graph_path):
        os.remove(graph_path)