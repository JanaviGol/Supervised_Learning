import streamlit as st
import pandas as pd
import joblib

# Load saved files
clf = joblib.load("best_classifier.pkl")
reg = joblib.load("best_regressor.pkl")
scaler = joblib.load("scaler.pkl")
feature_names = joblib.load("feature_names.pkl")

st.set_page_config(page_title="Smart Outcome Predictor", page_icon="🎓")
st.title("🎓 Smart Outcome Predictor")
st.write("Enter student details to predict **course completion** and **final score**.")

# ---- Inputs ----
col1, col2 = st.columns(2)

with col1:
    age = st.slider("Age", 18, 45, 25)
    gender = st.selectbox("Gender", ["Male", "Female"])
    education = st.selectbox("Education Level", ["School", "Graduate", "Postgraduate"])
    time_spent = st.slider("Time Spent (hours)", 2.0, 60.0, 30.0)
    sessions = st.slider("Number of Sessions", 1, 40, 15)

with col2:
    quiz_attempts = st.slider("Quiz Attempts", 1, 10, 5)
    assignment = st.slider("Assignment Score", 0.0, 100.0, 65.0)
    quiz = st.slider("Quiz Score", 0.0, 100.0, 60.0)
    midterm = st.slider("Midterm Score", 0.0, 100.0, 60.0)

# ---- Same encoding as the notebook ----
gender_num = 0 if gender == "Male" else 1
edu_num = {"School": 0, "Graduate": 1, "Postgraduate": 2}[education]

if st.button("🔮 Predict"):
    data = pd.DataFrame([[age, gender_num, edu_num, time_spent, sessions,
                          quiz_attempts, assignment, quiz, midterm]],
                        columns=feature_names)
    data_scaled = scaler.transform(data)

    # Classification
    result = clf.predict(data_scaled)[0]
    if result == 1:
        st.success("✅ The student is likely to COMPLETE the course.")
    else:
        st.error("⚠️ The student is likely to NOT complete the course.")

    if hasattr(clf, "predict_proba"):
        prob = clf.predict_proba(data_scaled)[0][1]
        st.write(f"Completion probability: **{prob * 100:.1f}%**")

    # Regression
    score = float(reg.predict(data_scaled)[0])
    score = max(0, min(100, score))
    st.info(f"📊 Predicted Final Score: **{score:.1f} / 100**")