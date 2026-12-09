# 🌿 Ayurvedic Dosha Prediction using ML

A Streamlit app that predicts your dominant Ayurvedic dosha (**Vata, Pitta or Kapha**) from a 25-question quiz, using a random forest classifier.


## Features
- One question at a time with a progress bar and Previous / Next navigation
- Prediction from a trained `RandomForestClassifier` (200 trees, 25 input features, 3 classes)
- Result page with lifestyle remedies for the predicted dosha
- Short guide to the three doshas on the same page

## How it works
1. `streamlit_app.py` loads the trained model (`dosha_rf_model.pkl`), the label encoders (`encoders.pkl`) and the answer labels (`display_map.json`).
2. Your 25 answers are encoded the same way as the training data.
3. The model returns the most likely dosha, which the app shows with remedies.

## Dataset
`ayurvedic_dosha_dataset.csv` has 5,000 rows and 25 questions (body frame, hair, skin, sleep pattern, mood, digestion and more) plus the `Dosha` label.

| Dosha | Rows |
|---|---|
| Kapha | 2,205 |
| Pitta | 1,835 |
| Vata | 960 |


## Tech stack
Python · Streamlit · scikit-learn · pandas · NumPy · joblib

## Setup
1. Clone the repo:
   ```bash
   git clone https://github.com/AditiKadam-09/Ayurvedic-Dosha-Prediction-using-ML.git
   cd Ayurvedic-Dosha-Prediction-using-ML
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   # Windows: .venv\Scripts\activate
   # macOS/Linux: source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the app:
   ```bash
   streamlit run streamlit_app.py
   ```

`requirements.txt` (create this file):
```
streamlit
joblib
numpy
pandas
scikit-learn==1.9.1
```
The model was saved with scikit-learn 1.9.1, so keep that version to avoid unpickling warnings.

## Project structure
```
├── streamlit_app.py            # Quiz UI and prediction
├── dosha_rf_model.pkl          # Trained random forest
├── encoders.pkl                # Label encoders
├── display_map.json            # Answer labels shown in the quiz
├── ayurvedic_dosha_dataset.csv # Training data
└── ML_PPT.pptx                 # Project presentation
```

## Limitations
- Educational project, **not medical advice**.
- Model accuracy is not reported yet. TODO: add the test accuracy and a confusion matrix.
- The training code is not in this repo yet. TODO: add the training notebook.
- The classes are imbalanced (Vata has the fewest rows).
