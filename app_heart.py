import streamlit as st
import numpy as np
import pickle

# 1. Page Configuration Setup
st.set_page_config(
    page_title="Cardio AI Diagnostic Hub",
    page_icon="❤️",
    layout="centered"
)

# 2. Premium Clean Theme (Fixed Input Box UI)
st.markdown("""
    <style>
    .stApp {
        background-image: linear-gradient(rgba(15, 23, 42, 0.85), rgba(15, 23, 42, 0.95)), 
                          url("https://images.unsplash.com/photo-1576091160399-112ba8d25d1d?q=80&w=1920&auto=format&fit=crop");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
        color: #f8fafc;
    }
    
    /* Input Container Blocks */
    div[data-baseweb="input"], div[data-baseweb="select"] {
        background-color: rgba(30, 41, 59, 0.8) !important;
        border: 1px solid #475569 !important;
        border-radius: 8px !important;
    }
    
    /* Text Color Fixes inside inputs */
    input {
        color: #fbbf24 !important;
        font-weight: bold !important;
    }
    
    /* Dropdown Selected Text Color Fix */
    div[data-testid="stSelectbox"] div div {
        color: #fbbf24 !important;
        font-weight: bold !important;
    }
    
    /* Labels Styling */
    label p {
        color: #e2e8f0 !important;
        font-weight: 600 !important;
        font-size: 14px !important;
        margin-bottom: 4px !important;
    }
    
    /* Button Layout Styling */
    div.stButton > button:first-child {
        background: linear-gradient(90deg, #dc2626 0%, #991b1b 100%);
        color: white !important;
        border-radius: 10px;
        border: none;
        padding: 14px 20px;
        font-size: 18px;
        font-weight: bold;
        box-shadow: 0 6px 20px rgba(220, 38, 38, 0.3);
        transition: all 0.3s ease;
        width: 100%;
        margin-top: 20px;
    }
    div.stButton > button:first-child:hover {
        background: linear-gradient(90deg, #ef4444 0%, #dc2626 100%);
        box-shadow: 0 0 25px #ef4444;
        color: #ffffff !important;
    }
    
    /* Results Display Window */
    .valuation-box {
        padding: 25px;
        border-radius: 12px;
        text-align: center;
        font-size: 24px;
        font-weight: bold;
        margin-top: 30px;
        background-color: rgba(30, 41, 59, 0.9);
        box-shadow: 0 10px 30px rgba(0,0,0,0.5);
    }
    .healthy {
        border: 2px solid #10b981;
        color: #10b981;
    }
    .defective {
        border: 2px solid #ef4444;
        color: #ef4444;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("❤️ Cardio Market AI Diagnostic Engine")
st.markdown("### Automated Predictive Screener using Logistic Regression")
st.write("Provide the 13 required clinical and physiological patient metrics below.")
st.markdown("---")

# 3. Load Saved Model Artifact
try:
    with open('heart_model.pkl', 'rb') as f_model:
        model = pickle.load(f_model)
except FileNotFoundError:
    st.error("🚨 File Loss Error: 'heart_model.pkl' could not be found. Please save your model using pickle first.")
    st.stop()

st.markdown("#### Patient Physiological Profile (13 Features)")

# Organizing 13 inputs into 3 balanced column sections
col1, col2, col3 = st.columns(3)

with col1:
    age = st.number_input("Age (years)", min_value=1, max_value=120, value=62)
    trestbps = st.number_input("Resting Blood Pressure (trestbps)", min_value=50, max_value=250, value=140)
    restecg = st.selectbox("Resting ECG Results (restecg)", options=[0, 1, 2], index=0)
    oldpeak = st.number_input("ST Depression Induced (oldpeak)", min_value=0.0, max_value=10.0, value=3.6, step=0.1)
    thal = st.selectbox("Thalassemia Status (thal)", options=[0, 1, 2, 3], index=2)

with col2:
    sex = st.selectbox("Biological Sex (sex)", options=[0, 1], format_func=lambda x: "Female (0)" if x == 0 else "Male (1)", index=0)
    chol = st.number_input("Serum Cholestoral mg/dl (chol)", min_value=100, max_value=600, value=268)
    thalach = st.number_input("Max Heart Rate Achieved (thalach)", min_value=50, max_value=250, value=160)
    slope = st.selectbox("Slope of Peak Exercise ST (slope)", options=[0, 1, 2], index=0)

with col3:
    cp = st.selectbox("Chest Pain Type (cp)", options=[0, 1, 2, 3], index=0)
    fbs = st.selectbox("Fasting Blood Sugar > 120 mg/dl (fbs)", options=[0, 1], index=0)
    exang = st.selectbox("Exercise Induced Angina (exang)", options=[0, 1], index=0)
    ca = st.selectbox("Major Vessels Colored (ca)", options=[0, 1, 2, 3, 4], index=2)

# 4. Prediction Execution
if st.button("RUN DIAGNOSTIC EVALUATION"):
    features = [age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal]
    input_array = np.asarray(features).reshape(1, -1)
    prediction = model.predict(input_array)
    
    if prediction[0] == 0:
        st.markdown(
            f'<div class="valuation-box healthy">'
            f'✔️ PATIENT DIAGNOSTIC ANALYSIS:<br>'
            f'<span style="font-size: 32px; color: #ffffff;">Healthy Heart Profile</span><br>'
            f'<span style="font-size: 14px; color: #cbd5e1;">No indicator findings matching active cardiac disease patterns.</span>'
            f'</div>', 
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            f'<div class="valuation-box defective">'
            f'⚠️ PATIENT DIAGNOSTIC ANALYSIS:<br>'
            f'<span style="font-size: 32px; color: #ffffff;">Defective Heart Profile</span><br>'
            f'<span style="font-size: 14px; color: #cbd5e1;">High correlation metrics detected matching cardiac abnormality profiles.</span>'
            f'</div>', 
            unsafe_allow_html=True
        )
