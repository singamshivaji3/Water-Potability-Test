
import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("models/best_water_potability_model.pkl")

st.set_page_config(
    page_title="AquaCheck | Water Quality AI",
    page_icon="💧",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #e0f7fa 0%, #f4fbff 50%, #e3f2fd 100%);
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1150px;
}

.hero {
    background: linear-gradient(120deg, #0061a8, #00a6b2, #20c9a6);
    padding: 35px;
    border-radius: 22px;
    color: white;
    text-align: center;
    box-shadow: 0 8px 25px rgba(0, 100, 150, 0.18);
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 42px;
    margin-bottom: 8px;
}

.hero p {
    color: #e8ffff;
    font-size: 17px;
}

.section-card {
    background: white;
    padding: 22px;
    border-radius: 18px;
    border: 1px solid #ccebf2;
    box-shadow: 0 5px 18px rgba(0, 90, 130, 0.07);
    margin-bottom: 18px;
}

.metric-card {
    background: linear-gradient(135deg, #ffffff, #e6f8ff);
    padding: 20px;
    border-radius: 16px;
    text-align: center;
    border: 1px solid #b9e7f1;
}

.metric-card h2 {
    color: #007c91;
    margin: 0;
}

.metric-card p {
    color: #426579;
    margin-bottom: 0;
}

.result-potable {
    background: linear-gradient(120deg, #d1fae5, #a7f3d0);
    border: 2px solid #10b981;
    border-radius: 18px;
    padding: 25px;
    text-align: center;
    color: #065f46;
    font-size: 24px;
    font-weight: bold;
}

.result-not {
    background: linear-gradient(120deg, #fff1f2, #fecdd3);
    border: 2px solid #f43f5e;
    border-radius: 18px;
    padding: 25px;
    text-align: center;
    color: #9f1239;
    font-size: 24px;
    font-weight: bold;
}

div.stButton > button {
    background: linear-gradient(90deg, #0077b6, #00b4d8);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 12px 25px;
    font-weight: bold;
    width: 100%;
}

div.stButton > button:hover {
    background: linear-gradient(90deg, #005f91, #0096b7);
    color: white;
    border: none;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

# Hero section
st.markdown("""
<div class="hero">
    <h1>💧 AquaCheck AI</h1>
    <p>Intelligent Water Potability Prediction System</p>
    <p>Explore water quality through Machine Learning</p>
</div>
""", unsafe_allow_html=True)

# Project metrics
m1, m2, m3 = st.columns(3)

with m1:
    st.markdown("""
    <div class="metric-card">
        <h2>09</h2>
        <p>Water Quality Parameters</p>
    </div>
    """, unsafe_allow_html=True)

with m2:
    st.markdown("""
    <div class="metric-card">
        <h2>SVM</h2>
        <p>Machine Learning Algorithm</p>
    </div>
    """, unsafe_allow_html=True)

with m3:
    st.markdown("""
    <div class="metric-card">
        <h2>62.20%</h2>
        <p>Test Accuracy</p>
    </div>
    """, unsafe_allow_html=True)

st.write("")

# Introduction
st.markdown("""
<div class="section-card">
    <h3>🌊 About AquaCheck AI</h3>
    <p>
    AquaCheck AI is a machine-learning-based water potability
    prediction application. It analyses nine water quality
    parameters and predicts whether a sample belongs to the
    potable or non-potable class.
    </p>
</div>
""", unsafe_allow_html=True)

st.write("")
st.subheader("🧪 Water Quality Analysis")
st.caption("Enter the water sample measurements below.")

# Input fields
col1, col2 = st.columns(2)

with col1:
    st.markdown("#### 🔬 Chemical Parameters")
    ph = st.number_input("pH", min_value=0.0, max_value=14.0, value=7.0)
    hardness = st.number_input("Hardness", min_value=0.0, value=196.0)
    solids = st.number_input("Total Dissolved Solids", min_value=0.0, value=20000.0)
    chloramines = st.number_input("Chloramines", min_value=0.0, value=7.0)
    sulfate = st.number_input("Sulfate", min_value=0.0, value=333.0)

with col2:
    st.markdown("#### 💧 Physical Parameters")
    conductivity = st.number_input("Conductivity", min_value=0.0, value=425.0)
    organic_carbon = st.number_input("Organic Carbon", min_value=0.0, value=14.0)
    trihalomethanes = st.number_input("Trihalomethanes", min_value=0.0, value=66.0)
    turbidity = st.number_input("Turbidity", min_value=0.0, value=4.0)

st.write("")

# Prediction
if st.button("🔍 ANALYSE WATER QUALITY"):

    input_data = pd.DataFrame([{
        "ph": ph,
        "Hardness": hardness,
        "Solids": solids,
        "Chloramines": chloramines,
        "Sulfate": sulfate,
        "Conductivity": conductivity,
        "Organic_carbon": organic_carbon,
        "Trihalomethanes": trihalomethanes,
        "Turbidity": turbidity
    }])

    prediction = model.predict(input_data)[0]

    st.markdown("### 📊 Analysis Result")

    if prediction == 1:
        st.markdown("""
        <div class="result-potable">
            💧 Model Prediction: POTABLE
            <p style="font-size:15px;font-weight:normal;">
            The model classified this sample as potable.
            </p>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="result-not">
            ⚠️ Model Prediction: NOT POTABLE
            <p style="font-size:15px;font-weight:normal;">
            The model classified this sample as non-potable.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.warning(
        "This is an educational machine-learning prediction. "
        "It does not establish that water is safe or unsafe to drink. "
        "Use certified laboratory testing for actual water safety decisions."
    )

# Model information
st.write("")
st.markdown("""
<div class="section-card">
    <h3>🤖 Machine Learning Model</h3>
    <p><b>Algorithm:</b> Support Vector Machine (SVM)</p>
    <p><b>Dataset:</b> Water Potability Dataset</p>
    <p><b>Input Features:</b> 9 water quality parameters</p>
    <p><b>Test Accuracy:</b> 62.20%</p>
    <p><b>ROC-AUC:</b> 0.644</p>
</div>
""", unsafe_allow_html=True)

# Footer
st.markdown("""
<div style="text-align:center; padding:20px; color:#477184;">
    <h4>💧 AquaCheck AI</h4>
    <p>Water Quality Analysis Powered by Machine Learning</p>
    <p>Developed as a VOIS Machine Learning Project</p>
</div>
""", unsafe_allow_html=True)
