import streamlit as st
import joblib
import pandas as pd

st.set_page_config(page_title="Message Intelligence System", page_icon="📩")
st.title("📩 Message Intelligence System")
st.write("Classify a message as **Spam** or **Legitimate** using KNN, SVM and Naive Bayes.")

bundle = joblib.load("models.pkl")
scaler, features, models = bundle["scaler"], bundle["features"], bundle["models"]

st.sidebar.header("⚙️ Message Features")
model_name = st.sidebar.selectbox("Choose Model", list(models.keys()))

msg_len   = st.sidebar.slider("Message Length", 5, 500, 120)
special   = st.sidebar.slider("Number of Special Characters", 0, 40, 3)
urls      = st.sidebar.slider("Number of URLs", 0, 10, 0)
keyword   = st.sidebar.slider("Keyword Frequency Score", 0.0, 1.0, 0.2)
activity  = st.sidebar.slider("Sender Activity Score", 0.0, 1.0, 0.4)
hour      = st.sidebar.slider("Hour of Day", 0, 23, 14)
weekend   = st.sidebar.selectbox("Is Weekend?", [0, 1])

if st.button("🔍 Predict"):
    row = pd.DataFrame([[msg_len, special, urls, keyword, activity, hour, weekend]], columns=features)
    row_scaled = scaler.transform(row)
    model = models[model_name]
    pred = model.predict(row_scaled)[0]

    if pred == 1:
        st.error("🚨 This message is SPAM")
    else:
        st.success("✅ This message is LEGITIMATE")

    if hasattr(model, "predict_proba"):
        proba = model.predict_proba(row_scaled)[0]
        st.write(f"**P(Legitimate):** {proba[0]:.2%}  |  **P(Spam):** {proba[1]:.2%}")
        st.progress(float(proba[1]))