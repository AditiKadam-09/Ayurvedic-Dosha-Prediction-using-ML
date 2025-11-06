import streamlit as st
import joblib
import numpy as np
import pandas as pd
import json
import warnings
from datetime import datetime

warnings.filterwarnings('ignore', category=UserWarning)

st.set_page_config(
    page_title="Ayurvedic Dosha Predictor",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed"
)

custom_css = """
<style>
    :root {
        --primary-green: #2d5016;
        --accent-gold: #d4af37;
        --light-cream: #faf6f1;
        --warm-beige: #e8dcc8;
        --text-dark: #1a1a1a;
        --vata-color: #8b7355;
        --pitta-color: #c85a17;
        --kapha-color: #2d5016;
    }

    * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
    }

    body {
        background: linear-gradient(135deg, #faf6f1 0%, #e8dcc8 100%);
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        color: #1a1a1a;
    }

    .main {
        background: transparent !important;
    }

    .stApp {
        background: linear-gradient(135deg, #faf6f1 0%, #e8dcc8 100%);
    }

    header[data-testid="stHeader"] {
        background: transparent !important;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    /* Hero Section */
    .hero-section {
        background: linear-gradient(135deg, #2d5016 0%, #1a3a0a 100%);
        color: #faf6f1;
        padding: 4rem 2rem;
        border-radius: 20px;
        margin-bottom: 3rem;
        text-align: center;
        box-shadow: 0 20px 60px rgba(45, 80, 22, 0.15);
        position: relative;
        overflow: hidden;
    }

    .hero-section::before {
        content: '';
        position: absolute;
        top: -50%;
        right: -50%;
        width: 500px;
        height: 500px;
        background: radial-gradient(circle, rgba(212, 175, 55, 0.1) 0%, transparent 70%);
        border-radius: 50%;
    }

    .hero-section h1 {
        font-size: 3.5rem;
        font-weight: 700;
        margin-bottom: 1rem;
        letter-spacing: -1px;
        position: relative;
        z-index: 1;
    }

    .hero-section p {
        font-size: 1.2rem;
        opacity: 0.95;
        max-width: 600px;
        margin: 0 auto;
        position: relative;
        z-index: 1;
        line-height: 1.6;
    }

    /* Question Card */
    .question-card {
        background: white;
        padding: 4rem 3rem;
        border-radius: 15px;
        box-shadow: 0 10px 40px rgba(45, 80, 22, 0.08);
        margin-bottom: 2rem;
        animation: slideIn 0.4s ease-out;
        min-height: 400px;
        display: flex;
        flex-direction: column;
        justify-content: center;
    }

    @keyframes slideIn {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    .question-number {
        color: #d4af37;
        font-size: 0.95rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 1rem;
    }

    .question-text {
        color: #2d5016;
        font-size: 2rem;
        font-weight: 700;
        margin-bottom: 2.5rem;
        line-height: 1.4;
    }

    /* Streamlit Selectbox Styling */
    .stSelectbox > div > div {
        background: #faf6f1;
        border: 3px solid #e8dcc8;
        border-radius: 12px;
        transition: all 0.3s ease;
        font-size: 1.1rem !important;
        padding: 0.75rem !important;
    }

    .stSelectbox > div > div:hover {
        border-color: #d4af37;
        background: #fff;
    }

    .stSelectbox > div > div:focus-within {
        border-color: #2d5016;
        box-shadow: 0 0 0 3px rgba(45, 80, 22, 0.1);
    }

    /* Progress Bar */
    .progress-container {
        margin-bottom: 2rem;
    }

    .progress-text {
        color: #2d5016;
        font-size: 0.9rem;
        font-weight: 600;
        margin-bottom: 0.5rem;
    }

    .progress-bar {
        height: 8px;
        background: #e8dcc8;
        border-radius: 4px;
        overflow: hidden;
    }

    .progress-fill {
        height: 100%;
        background: linear-gradient(90deg, #2d5016 0%, #d4af37 100%);
        transition: width 0.3s ease;
    }

    /* Navigation Buttons */
    .button-container {
        display: flex;
        gap: 1rem;
        margin-top: 3rem;
        justify-content: center;
    }

    .stButton > button {
        background: linear-gradient(135deg, #2d5016 0%, #1a3a0a 100%) !important;
        color: #faf6f1 !important;
        border: none !important;
        padding: 1rem 2rem !important;
        font-size: 1rem !important;
        font-weight: 600 !important;
        border-radius: 10px !important;
        transition: all 0.3s ease !important;
        cursor: pointer !important;
        box-shadow: 0 10px 30px rgba(45, 80, 22, 0.2) !important;
    }

    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 15px 40px rgba(45, 80, 22, 0.3) !important;
    }

    .stButton > button:active {
        transform: translateY(0) !important;
    }

    /* Result Cards */
    .result-card {
        padding: 2.5rem;
        border-radius: 15px;
        margin-top: 2rem;
        animation: slideUp 0.5s ease-out;
    }

    @keyframes slideUp {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    .result-card.vata {
        background: linear-gradient(135deg, #8b7355 0%, #5d4e37 100%);
        color: #faf6f1;
        border-left: 5px solid #d4af37;
    }

    .result-card.pitta {
        background: linear-gradient(135deg, #c85a17 0%, #8b3a0a 100%);
        color: #faf6f1;
        border-left: 5px solid #ffd700;
    }

    .result-card.kapha {
        background: linear-gradient(135deg, #2d5016 0%, #1a3a0a 100%);
        color: #faf6f1;
        border-left: 5px solid #90ee90;
    }

    .result-card h3 {
        font-size: 1.8rem;
        margin-bottom: 0.5rem;
        font-weight: 700;
    }

    .dosha-title {
        font-size: 2.5rem;
        font-weight: 700;
        margin: 1rem 0;
    }

    .remedies-list {
        margin-top: 1.5rem;
        display: grid;
        gap: 0.8rem;
    }

    .remedy-item {
        background: rgba(255, 255, 255, 0.1);
        padding: 0.8rem 1rem;
        border-radius: 8px;
        border-left: 3px solid rgba(255, 255, 255, 0.3);
        font-size: 0.95rem;
        transition: all 0.2s ease;
    }

    .remedy-item:hover {
        background: rgba(255, 255, 255, 0.15);
        transform: translateX(5px);
    }

    /* Info Box */
    .info-box {
        background: linear-gradient(135deg, #e8dcc8 0%, #f0e6d2 100%);
        border-left: 4px solid #2d5016;
        padding: 1.5rem;
        border-radius: 8px;
        margin-top: 2rem;
        color: #1a1a1a;
        font-size: 0.95rem;
        line-height: 1.6;
    }

    .info-box strong {
        color: #2d5016;
    }

    /* Divider */
    .divider {
        height: 2px;
        background: linear-gradient(90deg, transparent, #d4af37, transparent);
        margin: 2rem 0;
    }

    /* Footer */
    .footer {
        text-align: center;
        color: #666;
        margin-top: 3rem;
        font-size: 0.9rem;
        padding: 2rem;
    }

    /* Responsive */
    @media (max-width: 768px) {
        .hero-section h1 {
            font-size: 2.2rem;
        }

        .question-card {
            padding: 2rem 1.5rem;
            min-height: 350px;
        }

        .question-text {
            font-size: 1.5rem;
        }

        .button-container {
            flex-direction: column;
        }
    }

   /* 🌿 Full-width Radio Button Container */
    div[role="radiogroup"] {
        background: #faf6f1;
        border: 2px solid #e8dcc8;
        border-radius: 12px;
        padding: 1.2rem 1.5rem;
        box-shadow: 0 5px 15px rgba(45, 80, 22, 0.08);
        transition: all 0.3s ease;
        width: 100% !important;
        display: block;
        margin-top: 1rem;
    }

    div[role="radiogroup"]:hover {
        border-color: #d4af37;
        background: #fffaf2;
    }

/* 🌸 Radio button labels */
    .stRadio > label {
        color: #2d5016 !important;
        font-weight: 600 !important;
    }

    .stRadio > div > label {
        font-size: 1.1rem !important;
        padding: 0.4rem 0 !important;
        width: 100%;
    }

/* 🌸 Rounded gold-accented radio buttons */
    div[role="radiogroup"] label > div:first-child > div {
        width: 18px !important;
        height: 18px !important;
        border-radius: 50%;
        border: 2px solid var(--accent-gold) !important;
        background: transparent !important;
        transition: all 0.3s ease;
    }

    div[role="radiogroup"] label > div:first-child > div[aria-checked="true"] {
        background: var(--accent-gold) !important;
        box-shadow: 0 0 6px rgba(212, 175, 55, 0.5);
    }

</style>
"""

st.markdown(custom_css, unsafe_allow_html=True)

@st.cache_resource
def load_artifacts():
    """Load the saved model, encoders, and display_map"""
    try:
        model = joblib.load('dosha_rf_model.pkl')
        encoders = joblib.load('encoders.pkl')

        with open('display_map.json', 'r') as f:
            display_map = json.load(f)

        dosha_remedies = {
            "Vata": [
                "🌾 Sesame oil massage (Abhyanga)",
                "🥛 Warm milk with ghee",
                "🧘 Grounding meditation practices",
                "🌰 Warm nuts and seeds",
                "⏰ Regular daily routine",
                "🎵 Calming music and sounds"
            ],
            "Pitta": [
                "🧊 Coconut oil cooling massage",
                "💧 Coconut water and cooling drinks",
                "🌙 Evening yoga and stretching",
                "🥒 Cooling cucumber and mint foods",
                "🌊 Swimming in cool water",
                "😌 Anger management practices"
            ],
            "Kapha": [
                "🔥 Warm ginger and spice tea",
                "🌶 Stimulating spicy foods",
                "🏃 Morning energizing walks",
                "☀ Sun exposure and warmth",
                "💪 Vigorous exercise",
                "🍃 Detoxifying herbal cleanses"
            ]
        }

        feature_cols = [col for col in encoders.keys() if col != 'Dosha']

        return model, encoders, display_map, dosha_remedies, feature_cols

    except FileNotFoundError as e:
        st.error("⚠ Required files not found!")
        st.error("Make sure these files are in the same folder: dosha_rf_model.pkl, encoders.pkl, display_map.json")
        return None
    except Exception as e:
        st.error(f"❌ Error loading artifacts: {e}")
        return None

loaded_data = load_artifacts()

if loaded_data is None:
    pass
else:
    model, encoders, display_map, dosha_remedies, feature_cols = loaded_data

    st.markdown("""
    <div class="hero-section">
        <h1>🌿 Ayurvedic Dosha Predictor 🌿</h1>
        <p>Discover your unique constitutional type through ancient Ayurvedic wisdom combined with modern AI</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    if 'current_question' not in st.session_state:
        st.session_state.current_question = 0
    if 'answers' not in st.session_state:
        st.session_state.answers = {}

    total_questions = len(feature_cols)
    current_idx = st.session_state.current_question

    st.markdown('<div class="progress-container">', unsafe_allow_html=True)
    progress_percent = ((current_idx) / total_questions) * 100
    st.markdown(f"""
    <div class="progress-text">Question {current_idx + 1} of {total_questions}</div>
    <div class="progress-bar">
        <div class="progress-fill" style="width: {progress_percent}%"></div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    if current_idx < total_questions:
        current_feature = feature_cols[current_idx]
        options = list(display_map[current_feature].values())

        # 🌿 Single question card that includes the question + radio buttons
        st.markdown(f"""
        <div class="question-card">
            <div class="question-number">Question {current_idx + 1} of {total_questions}</div>
            <div class="question-text">{current_feature.strip()}</div>
        """, unsafe_allow_html=True)

        # 🌿 Radio buttons directly below question text
        answer = st.radio(
            label="Choose one:",
            options=options,
            key=f"answer_{current_idx}",
            label_visibility="collapsed"
        )

        st.markdown("</div>", unsafe_allow_html=True)

        st.session_state.answers[current_feature] = answer

        col1, col2, col3 = st.columns([1, 1, 1])

        with col1:
            if current_idx > 0:
                if st.button("← Previous", use_container_width=True):
                    st.session_state.current_question -= 1
                    st.rerun()

        with col3:
            if current_idx < total_questions - 1:
                if st.button("Next →", use_container_width=True):
                    st.session_state.current_question += 1
                    st.rerun()
            else:
                if st.button("✨ Get My Dosha Result", use_container_width=True):
                    st.session_state.current_question = total_questions
                    st.rerun()

    else:
        user_inputs = st.session_state.answers
        submitted = True

    submitted = st.session_state.get('submitted', False)
    if current_idx >= total_questions:
        submitted = True
    if submitted and current_idx >= total_questions:
        try:
            encoded_inputs = []

            for feature in feature_cols:
                selected_label = user_inputs[feature]
                encoder = encoders[feature]
                encoded_val = encoder.transform([selected_label])[0]
                encoded_inputs.append(encoded_val)

            user_array = np.array(encoded_inputs).reshape(1, -1)
            pred_num = model.predict(user_array)
            pred_label = encoders['Dosha'].inverse_transform(pred_num)[0]

            dosha_class = pred_label.lower()

            st.markdown(f"""
            <div class="result-card {dosha_class}">
                <h3>Your Constitutional Type</h3>
                <div class="dosha-title">{pred_label}</div>
                <p style="font-size: 1.05rem; opacity: 0.95; margin-bottom: 1.5rem;">
                    Your body and mind are predominantly governed by {pred_label} dosha energies.
                </p>
                <h4 style="margin-top: 1.5rem; margin-bottom: 1rem; font-size: 1.3rem;">🎯 Personalized Remedies & Recommendations:</h4>
                <div class="remedies-list">
            """, unsafe_allow_html=True)

            remedies = dosha_remedies.get(pred_label, ["General healthy diet and balance"])
            for remedy in remedies:
                st.markdown(f'<div class="remedy-item">{remedy}</div>', unsafe_allow_html=True)

            st.markdown('</div></div>', unsafe_allow_html=True)

            st.balloons()

        except Exception as e:
            st.error(f"❌ Error during prediction: {e}")

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    dosha_info = {
        "Vata": {
            "icon": "🌬",
            "elements": "Air & Ether",
            "qualities": "Light, Mobile, Cold, Dry",
            "description": "Vata governs movement and communication.\n Vata-dominant people are creative, energetic, quick-thinking."
        },
        "Pitta": {
            "icon": "🔥",
            "elements": "Fire & Water",
            "qualities": "Hot, Sharp, Liquid",
            "description": "Pitta controls metabolism and digestion.\n Pitta-dominant people are ambitious, intelligent, and passionate."
        },
        "Kapha": {
            "icon": "🌊",
            "elements": "Water & Earth",
            "qualities": "Heavy, Stable, Cool, Moist",
            "description": "Kapha provides structure and stability.\n Kapha-dominant people are calm, grounded, and compassionate."
        }
    }

    st.markdown("<h2 style='text-align: center; color: #2d5016; margin: 2rem 0;'>Understanding the Three Doshas</h2>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, #8b7355 0%, #5d4e37 100%); color: white; padding: 2rem; border-radius: 12px; text-align: center;">
            <h3 style="font-size: 1.8rem; margin-bottom: 0.5rem;">{dosha_info['Vata']['icon']} Vata</h3>
            <p style="font-size: 0.9rem; opacity: 0.9; margin-bottom: 1rem;"><strong>{dosha_info['Vata']['elements']}</strong></p>
            <p style="font-size: 0.85rem; line-height: 1.6;">{dosha_info['Vata']['description']}</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, #c85a17 0%, #8b3a0a 100%); color: white; padding: 2rem; border-radius: 12px; text-align: center;">
            <h3 style="font-size: 1.8rem; margin-bottom: 0.5rem;">{dosha_info['Pitta']['icon']} Pitta</h3>
            <p style="font-size: 0.9rem; opacity: 0.9; margin-bottom: 1rem;"><strong>{dosha_info['Pitta']['elements']}</strong></p>
            <p style="font-size: 0.85rem; line-height: 1.6;">{dosha_info['Pitta']['description']}</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, #2d5016 0%, #1a3a0a 100%); color: white; padding: 2rem; border-radius: 12px; text-align: center;">
            <h3 style="font-size: 1.8rem; margin-bottom: 0.5rem;">{dosha_info['Kapha']['icon']} Kapha</h3>
            <p style="font-size: 0.9rem; opacity: 0.9; margin-bottom: 1rem;"><strong>{dosha_info['Kapha']['elements']}</strong></p>
            <p style="font-size: 0.85rem; line-height: 1.6;">{dosha_info['Kapha']['description']}</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="info-box">
        <strong>📋 Disclaimer:</strong> This prediction is based on a machine learning model trained on Ayurvedic principles and is for educational purposes only.
        Results represent your likely dosha constitution but should not replace professional medical consultation.
        Always consult with a certified Ayurvedic practitioner or healthcare provider for personalized medical advice and treatment.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="footer">
        <p>🌿 Ayurvedic Dosha Predictor | Bridging Ancient Wisdom with Modern Technology</p>
        <p style="font-size: 0.85rem; opacity: 0.7; margin-top: 0.5rem;">© 2024 | All Rights Reserved</p>
    </div>
    """, unsafe_allow_html=True)