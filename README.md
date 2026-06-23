**# ❤️ Cardio Market AI Diagnostic Engine

A premium, end-to-end Machine Learning web application that predicts the presence of heart disease in patients based on their detailed clinical profiles and physiological metrics. The web dashboard layer is engineered dynamically using **Streamlit** and utilizes a serialized **Logistic Regression** model.

🔗 **Live Web Application: https://heartdiseasepridection-crdhbmckp9ikqvrfqjfjld.streamlit.app/

---

## 📐 Project Overview
This project leverages data analytics and supervised machine learning to deliver automated predictive screenings for cardiovascular health. The dataset tracks several critical biological and diagnostic biomarkers, enabling instant clinical risk evaluation into binary risk metrics (Healthy Heart Profile vs. Defective Heart Profile).

### 📊 Dataset & Feature Specifications
The machine learning pipeline evaluates 13 primary physiological features to establish binary diagnostic trends:
* **Age:** Patient age expressed in total absolute years.
* **Sex:** Biological indicator of sex at birth (Categorically encoded: Female = 0, Male = 1).
* **CP (Chest Pain Type):** Typology classification of reported chest pain (Categorically encoded: Typical Angina = 0, Atypical Angina = 1, Non-anginal Pain = 2, Asymptomatic = 3).
* **Trestbps:** Resting blood pressure measured in mm Hg upon hospital admission.
* **Chol:** Serum cholesterol levels quantified via clinical lab analysis (measured in mg/dl).
* **FBS:** Fasting blood sugar thresholds (Categorically encoded: Blood Sugar ≤ 120 mg/dl = 0, Blood Sugar > 120 mg/dl = 1).
* **Restecg:** Resting electrocardiographic readings (Categorically encoded: Normal = 0, ST-T Wave Abnormality = 1, Left Ventricular Hypertrophy = 2).
* **Thalach:** Maximum internal heart rate achieved during clinical stress test protocols.
* **Exang:** Exercise-induced angina occurrences (Categorically encoded: No = 0, Yes = 1).
* **Oldpeak:** ST depression induced by physical exercise relative to baseline rest states.
* **Slope:** The slope metric mapping the peak exercise ST segment (Categorically encoded: Upsloping = 0, Flat = 1, Downsloping = 2).
* **Ca:** Number of major fluoroscopy-colored vessels (Integer scale tracking range: 0–4).
* **Thal:** Thalassemia blood disorder diagnostic classification (Categorically encoded: Null = 0, Fixed Defect = 1, Normal = 2, Reversible Defect = 3).

---

## 🛠️ Tech Stack & Implementation Matrix
* **Data Processing & Manipulation:** Python, Pandas, NumPy
* **Machine Learning Framework:** Scikit-Learn (Logistic Regression & Classification Matrix)
* **Web Dashboard Engine:** Streamlit (Custom UI styling layout)
* **Model Serialization:** Pickle

### Model Evaluation Profile
The performance metrics captured during training and validation checkpoints indicate high accuracy:
* **Logistic Regression Training Accuracy Score:** `~0.8419` (84.19%)
* **Logistic Regression Validation Accuracy Score:** `~0.9354` (93.54%)

---

## 📁 Repository Structure
```text
├── HEART_DISEASE_PRIDECTION.ipynb  # Jupyter Notebook containing EDA, pre-processing, and training pipelines
├── app_heart.py                   # Main standalone styled Streamlit web application deployment file
├── heart_model.pkl                # Serialized and trained Logistic Regression model artifact
└── requirements.txt               # Python dependencies configuration for the deployment server environment**
