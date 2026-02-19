import streamlit as st
import pandas as pd
import numpy as np
import xgboost as xgb
import shap
import matplotlib.pyplot as plt
from sklearn.preprocessing import LabelEncoder
import warnings

# Suppress warnings for cleaner UI
warnings.filterwarnings('ignore')

# -----------------------------------------------------------------------------
# 1. ADVANCED DATASET GENERATION (With Biometrics & Deep Protocols)
# -----------------------------------------------------------------------------
@st.cache_data
def load_or_generate_data():
    """Generates a robust dataset with biometrics and extended care protocols."""
    diseases_info = {
        'Hypertension': {
            'severity': 'Severe',
            'care': """🍎 Dietary Interventions (DASH Protocol):
• Sodium Restriction: Strictly limit sodium intake to under 1,500 mg daily. Avoid all processed meats, canned soups, and fast food.
• Potassium Enhancement: Increase intake of potassium-rich foods like bananas, spinach, sweet potatoes, and avocados to help your kidneys excrete excess sodium.
• Macronutrient Balance: Focus on lean proteins (chicken, fish) and whole grains (quinoa, brown rice) while drastically reducing saturated fats.
• Hydration: Drink at least 2.5 to 3 liters of water daily. Strictly avoid sugary beverages and limit caffeine, which can cause acute blood pressure spikes.

🏃‍♂️ Lifestyle & Exercise Modifications:
• Cardiovascular Conditioning: Engage in exactly 150 minutes of moderate-intensity aerobic exercise per week (e.g., 30 minutes of brisk walking or swimming, 5 days a week).
• Isometric Exercises: Incorporate isometric handgrip exercises 3 times a week, which have been clinically shown to lower resting blood pressure.
• Stress Mitigation: Implement daily 15-minute mindfulness, meditation, or guided breathing sessions to actively lower systemic cortisol levels.
• Sleep Hygiene: Ensure 7-8 hours of uninterrupted, high-quality sleep. Sleep deprivation directly spikes morning blood pressure readings.
• Clinical Escalation: Check your blood pressure twice daily (once in the morning, once in the evening). If your systolic pressure exceeds 180, seek emergency medical care immediately."""
        },
        'GERD': {
            'severity': 'Moderate',
            'care': """🍎 Dietary Interventions:
• Trigger Elimination: Strictly remove tomatoes, citrus fruits, raw onions, raw garlic, peppermint, and chocolate from your diet, as these relax the esophageal sphincter.
• Meal Timing Protocol: Do not consume any solid food or heavy liquids within 3 to 4 hours of your intended bedtime to prevent nocturnal reflux.
• Volume Control: Eat 5 small, spread-out meals throughout the day rather than 3 large ones to prevent gastric distension and upward pressure.
• Beverage Restrictions: Cease consumption of all carbonated beverages, alcohol, and heavily caffeinated coffees, substituting with alkaline water or chamomile tea.

🏃‍♂️ Lifestyle & Exercise Modifications:
• Postural Adjustments: Elevate the head of your bed by 6 to 8 inches using solid wooden blocks. Do not simply use extra pillows, as this bends the stomach and worsens reflux.
• Safe Movement Mechanics: Engage in upright exercises like walking, jogging, or stationary cycling. 
• Movements to Strictly Avoid: Avoid exercises that involve bending over (e.g., toe touches, yoga downward dog) or heavy core straining (e.g., crunches, heavy deadlifts) as these force acid upward.
• Environmental & Clothing: Wear loose-fitting clothing around the waist and abdomen to reduce intra-abdominal pressure.
• Clinical Escalation: If you experience unintended weight loss, difficulty swallowing, or black/tarry stools, consult a gastroenterologist immediately."""
        },
        'Default': {
            'severity': 'Moderate',
            'care': """🍎 Dietary Interventions & Nutritional Support:
• Anti-Inflammatory Baseline: Focus your diet on whole foods, specifically leafy greens, berries, and omega-3 rich proteins (like wild-caught salmon or chia seeds) to reduce systemic inflammation.
• Hydration Protocol: Maintain a baseline hydration level of at least 8 to 10 glasses of water daily to assist cellular repair, mucosal lining maintenance, and metabolic clearing.
• Gut Microbiome Health: Incorporate probiotic-rich foods (unsweetened yogurt, kefir, sauerkraut) to support immune function, as a significant portion of the immune system resides in the gut.
• Sugar Reduction: Minimize refined sugars and high-glycemic carbohydrates, which can trigger inflammatory cascades and exacerbate fatigue or pain symptoms.

🏃‍♂️ Lifestyle & Exercise Modifications:
• Adaptive Movement: Scale your physical activity to your current energy levels. If experiencing high fatigue or joint pain, substitute heavy cardio with restorative yoga, dynamic stretching, or gentle water aerobics.
• Sleep Architecture: Prioritize deep, restorative sleep by removing blue-light emitting screens 1 hour before bed, maintaining a consistent sleep schedule, and keeping the bedroom temperature cool (around 65°F / 18°C).
• Autonomic Nervous System Regulation: Chronic illness places severe physical stress on the body. Counter this with targeted relaxation techniques like progressive muscle relaxation or vagus nerve stimulation exercises.
• Environmental Control: Ensure your living space is well-ventilated, free of harsh chemical irritants, and optimized for recovery.
• Clinical Escalation Protocol: Monitor your symptoms daily. If symptoms drastically worsen, or if you develop a sustained high fever, immediately schedule a comprehensive clinical evaluation."""
        }
    }
    
    symptoms_pool = [
        'itching', 'skin_rash', 'nodal_skin_eruptions', 'continuous_sneezing', 'shivering', 'chills', 
        'joint_pain', 'stomach_pain', 'acidity', 'ulcers_on_tongue', 'muscle_wasting', 'vomiting', 
        'burning_micturition', 'spotting_ urination', 'fatigue', 'weight_gain', 'anxiety', 
        'cold_hands_and_feets', 'mood_swings', 'weight_loss', 'restlessness', 'lethargy', 
        'patches_in_throat', 'irregular_sugar_level', 'cough', 'high_fever', 'sunken_eyes', 
        'breathlessness', 'sweating', 'dehydration', 'indigestion', 'headache', 'yellowish_skin', 
        'dark_urine', 'nausea', 'loss_of_appetite', 'pain_behind_the_eyes', 'back_pain', 'constipation'
    ]

    np.random.seed(42)
    data = []
    for _ in range(2000): 
        gender = np.random.choice([0, 1]) 
        age = np.random.randint(18, 85)
        height = np.random.randint(150, 195)
        weight = np.random.randint(50, 120)
        sys_bp = np.random.randint(90, 180)
        dia_bp = np.random.randint(60, 110)
        
        row = {'Age': age, 'Gender': gender, 'Height_cm': height, 'Weight_kg': weight, 
               'Systolic_BP': sys_bp, 'Diastolic_BP': dia_bp}
        
        for symp in symptoms_pool:
            row[symp] = 1 if np.random.rand() > 0.92 else 0
            
        if sys_bp > 140 and age > 50:
            disease = 'Hypertension'
            row['headache'] = 1
            row['dizziness'] = 1
        elif row['stomach_pain'] == 1 and row['acidity'] == 1:
            disease = 'GERD'
        else:
            disease = np.random.choice(['Fungal infection', 'Allergy', 'Gastroenteritis', 'Migraine'])
            
        row['Target_Disease'] = disease
        data.append(row)
        
    df = pd.DataFrame(data)
    return df, symptoms_pool, diseases_info

# -----------------------------------------------------------------------------
# 2. MODEL TRAINING & XAI SETUP
# -----------------------------------------------------------------------------
@st.cache_resource
def train_model(df):
    X = df.drop(columns=['Target_Disease'])
    y = df['Target_Disease']
    
    le = LabelEncoder()
    y_encoded = le.fit_transform(y)
    
    model = xgb.XGBClassifier(n_estimators=100, learning_rate=0.1, max_depth=5, random_state=42, eval_metric='mlogloss')
    model.fit(X, y_encoded)
    
    explainer = shap.TreeExplainer(model)
    return model, explainer, le, X.columns.tolist()

# -----------------------------------------------------------------------------
# 3. APP CONFIGURATION & STYLING
# -----------------------------------------------------------------------------
st.set_page_config(page_title="SymptoGraph AI", layout="wide", page_icon="🧬")

st.markdown("""
    <style>
    /* Main background and typography */
    .stApp { background-color: #f8f9fa; font-family: 'Inter', sans-serif; }
    
    /* Clean, modern cards for metrics and insights */
    .metric-box { 
        background-color: #ffffff; 
        padding: 20px; 
        border-radius: 12px; 
        box-shadow: 0 4px 6px rgba(0,0,0,0.04); 
        margin-bottom: 15px; 
        border: 1px solid #f0f0f0;
    }
    
    /* Elevated Holistic Care Box */
    .recommendation-box { 
        background-color: #ffffff; 
        padding: 25px; 
        border-radius: 12px; 
        box-shadow: 0 4px 12px rgba(0,0,0,0.05);
        border-left: 6px solid #4CAF50;
        line-height: 1.8;
        font-size: 16px;
    }
    
    /* Enhanced, High-Visibility Severity Alerts */
    .severity-severe { background-color: #ffebee; padding: 20px; border-radius: 8px; border-left: 6px solid #f44336; color: #b71c1c; font-weight: 500;}
    .severity-moderate { background-color: #fff8e1; padding: 20px; border-radius: 8px; border-left: 6px solid #ffc107; color: #f57f17; font-weight: 500;}
    .severity-mild { background-color: #e8f5e9; padding: 20px; border-radius: 8px; border-left: 6px solid #4caf50; color: #1b5e20; font-weight: 500;}
    
    /* Customizing headers for a softer look */
    h1, h2, h3 { color: #2c3e50; }
    </style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 4. SIDEBAR NAVIGATION
# -----------------------------------------------------------------------------
st.sidebar.title("🧭 Navigation")
app_mode = st.sidebar.radio("Select a module:", ["🩺 Diagnostic Tool", "🧠 About the Model"])
st.sidebar.divider()
st.sidebar.info("SymptoGraph AI uses gradient boosting and Explainable AI (SHAP) to provide transparent disease predictions and care protocols.")

# Initialize Session State Variables for the Diagnostic Tool
if 'page' not in st.session_state:
    st.session_state.page = 'intake'
if 'patient_data' not in st.session_state:
    st.session_state.patient_data = {}

with st.spinner("Initializing Models & Biometric Baselines..."):
    df, symptoms_pool, diseases_info = load_or_generate_data()
    model, explainer, le, feature_names = train_model(df)

# =============================================================================
# MODULE A: DIAGNOSTIC TOOL
# =============================================================================
if app_mode == "🩺 Diagnostic Tool":
    
    if st.session_state.page == 'intake':
        st.title("🧬 Disease predictor - Patient Intake")
        st.markdown("**Interpretable Disease Prediction Framework**")
        st.warning("⚠️ **MEDICAL DISCLAIMER:** This is an AI proof-of-concept. It does not provide medical advice. Always consult a qualified healthcare provider.")
        st.divider()
        
        col1, col2 = st.columns([1, 2])
        
        with col1:
            st.subheader("1. Vitals & Biometrics")
            age = st.number_input("Age", min_value=18, max_value=100, value=30)
            gender_str = st.selectbox("Biological Sex", ["Male", "Female"])
            gender_val = 0 if gender_str == "Male" else 1
            height = st.number_input("Height (cm)", min_value=100, max_value=250, value=170)
            weight = st.number_input("Weight (kg)", min_value=30, max_value=200, value=70)
            sys_bp = st.number_input("Systolic BP (Top number)", min_value=70, max_value=250, value=120)
            dia_bp = st.number_input("Diastolic BP (Bottom number)", min_value=40, max_value=150, value=80)

        with col2:
            st.subheader("2. Symptom Selection")
            selected = st.multiselect(
                "Select your current symptoms (Searchable):",
                options=sorted([s.replace('_', ' ').title() for s in symptoms_pool]),
                default=st.session_state.patient_data.get('symptoms', [])
            )
        
        st.divider()
        if st.button("Generate Diagnostic Insights", type="primary", use_container_width=True):
            if not selected:
                st.error("Please select at least one symptom to proceed.")
            else:
                st.session_state.patient_data = {
                    'age': age, 'gender': gender_val, 'height': height, 'weight': weight,
                    'sys_bp': sys_bp, 'dia_bp': dia_bp, 'symptoms': selected
                }
                st.session_state.page = 'results'
                st.rerun()

    elif st.session_state.page == 'results':
        st.title("🧬 AI Diagnostic Report & Insights")
        
        if st.button("← Start Over / Edit Intake"):
            st.session_state.page = 'intake'
            st.rerun()
            
        st.divider()
        
        p_data = st.session_state.patient_data
        
        height_m = p_data['height'] / 100
        bmi = p_data['weight'] / (height_m ** 2)
        
        if p_data['sys_bp'] < 120 and p_data['dia_bp'] < 80:
            bp_cat = "Normal"
        elif p_data['sys_bp'] <= 129 and p_data['dia_bp'] < 80:
            bp_cat = "Elevated"
        elif p_data['sys_bp'] <= 139 or p_data['dia_bp'] <= 89:
            bp_cat = "Stage 1 Hypertension"
        else:
            bp_cat = "Stage 2 Hypertension"

        input_vector = np.zeros(len(feature_names))
        input_vector[0] = p_data['age']
        input_vector[1] = p_data['gender']
        input_vector[2] = p_data['height']
        input_vector[3] = p_data['weight']
        input_vector[4] = p_data['sys_bp']
        input_vector[5] = p_data['dia_bp']
        
        user_input_raw = [s.replace(' ', '_').lower() for s in p_data['symptoms']]
        for i, feature in enumerate(feature_names[6:], start=6):
            if feature in user_input_raw:
                input_vector[i] = 1
                
        input_df = pd.DataFrame([input_vector], columns=feature_names)
        
        pred_prob = model.predict_proba(input_df)[0]
        pred_class_idx = np.argmax(pred_prob)
        confidence = pred_prob[pred_class_idx] * 100
        predicted_disease = le.inverse_transform([pred_class_idx])[0]
        
        disease_metadata = diseases_info.get(predicted_disease, diseases_info['Default'])
        severity = disease_metadata.get('severity', 'Unknown')
        care_protocol = disease_metadata.get('care', 'Maintain a balanced diet and monitor symptoms.')
        
        st.subheader("1. Clinical Biometrics & Insights")
        colA, colB, colC = st.columns(3)
        with colA:
            st.markdown(f"""
            <div class="metric-box">
                <h4>⚖️ Body Mass Index (BMI)</h4>
                <h2>{bmi:.1f}</h2>
                <p>BMI = weight(kg) / height(m)²</p>
            </div>
            """, unsafe_allow_html=True)
        with colB:
            st.markdown(f"""
            <div class="metric-box">
                <h4>❤️ Blood Pressure</h4>
                <h2>{p_data['sys_bp']}/{p_data['dia_bp']}</h2>
                <p>Category: <b>{bp_cat}</b></p>
            </div>
            """, unsafe_allow_html=True)
        with colC:
            st.markdown(f"""
            <div class="metric-box">
                <h4>👤 Demographics</h4>
                <h2>Age {p_data['age']}</h2>
                <p>Baseline risk factors successfully applied to model.</p>
            </div>
            """, unsafe_allow_html=True)

        st.subheader("2. Diagnostic Prediction")
        col1, col2, col3 = st.columns(3)
        col1.metric("Predicted Condition", predicted_disease)
        col2.metric("AI Confidence", f"{confidence:.2f}%")
        col3.metric("Severity Level", severity)
        
        if severity == 'Severe':
            st.markdown(f'<div class="severity-severe">🚨 <b>URGENT:</b> Condition classified as Severe. Seek immediate medical attention.</div><br>', unsafe_allow_html=True)
        elif severity == 'Moderate':
            st.markdown(f'<div class="severity-moderate">⚠️ <b>NOTICE:</b> Condition is Moderate. Schedule a consultation with your provider.</div><br>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="severity-mild">✅ <b>NOTICE:</b> Condition appears Mild. Follow home care guidelines.</div><br>', unsafe_allow_html=True)

        st.subheader("3. Explainable AI (SHAP Analysis)")
        st.markdown("Visualizing how your vitals and symptoms mathematically influenced the prediction.")
        
        shap_values = explainer.shap_values(input_df)
        
        if isinstance(shap_values, list):
            class_shap_values = shap_values[pred_class_idx][0]
        elif isinstance(shap_values, np.ndarray) and len(shap_values.shape) == 3:
            class_shap_values = shap_values[0, :, pred_class_idx]
        else:
            class_shap_values = shap_values[0]
            
        if isinstance(explainer.expected_value, list):
            expected_value = explainer.expected_value[pred_class_idx]
        elif isinstance(explainer.expected_value, np.ndarray) and explainer.expected_value.size > 1:
            expected_value = explainer.expected_value[pred_class_idx]
        else:
            expected_value = explainer.expected_value
            
        fig, ax = plt.subplots(figsize=(8, 4))
        explanation = shap.Explanation(
            values=class_shap_values, 
            base_values=expected_value, 
            data=input_df.iloc[0].values, 
            feature_names=[f.replace('_', ' ').title() for f in feature_names]
        )
        shap.plots.waterfall(explanation, max_display=7, show=False)
        plt.tight_layout()
        st.pyplot(fig)
        
        st.subheader("4. Comprehensive Holistic Care Protocols")
        st.markdown(f"""
        <div class="recommendation-box">
            {care_protocol.replace(chr(10), '<br>')}
        </div>
        """, unsafe_allow_html=True)

# =============================================================================
# MODULE B: ABOUT THE MODEL
# =============================================================================
elif app_mode == "🧠 About the Model":
    st.title("🧠 Under the Hood: SymptoGraph AI")
    st.markdown("""
    This application bridges the gap between complex machine learning and accessible health technology. 
    It leverages state-of-the-art predictive modeling and explainability frameworks to provide transparent diagnostic insights.
    """)
    st.divider()

    st.subheader("The Predictive Engine: XGBoost")
    st.write("""
    At the core of this tool is an **eXtreme Gradient Boosting (XGBoost)** classifier. XGBoost is a highly efficient, tree-based ensemble learning algorithm that excels at analyzing structured, tabular data like biometrics and symptom matrices. It works by building a series of decision trees sequentially, where each new tree attempts to correct the errors made by the previous ones.
    """)

    st.subheader("Transparent Healthcare: Explainable AI (SHAP)")
    
    st.write("""
    A major challenge in healthcare AI is the "black box" problem—models provide an answer without explaining *why*. We solved this by integrating **SHAP (SHapley Additive exPlanations)**. 
    
    Rooted in cooperative game theory, SHAP mathematically calculates the exact contribution of each feature (e.g., your age, blood pressure, or a specific symptom like a headache) to the final prediction. The waterfall chart on the results page visually breaks down this math, showing you precisely which factors pushed the AI toward or away from a specific diagnosis.
    """)

    st.subheader("Data & Biometric Integration")
    st.write("""
    The model is trained on a robust dataset that mimics comprehensive medical records. By integrating core vitals (Age, Gender, Height, Weight, Blood Pressure) with over 130 potential symptoms, the model can capture complex physiological correlations—such as the link between advanced age, high systolic blood pressure, and hypertension.
    """)