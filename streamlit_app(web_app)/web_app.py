
import streamlit as st
import joblib
import os

# Get the current directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Model file paths
MODEL_PATH = os.path.join(BASE_DIR, "spam_sms_detector.pkl")
TFIDF_PATH = os.path.join(BASE_DIR, "tfidf.pkl")

# Check files
if not os.path.exists(MODEL_PATH):
    st.error("Model file not found: spam_sms_detector.pkl")
    st.stop()

if not os.path.exists(TFIDF_PATH):
    st.error("TF-IDF file not found: tfidf.pkl")
    st.stop()

# Load model and vectorizer
model = joblib.load(MODEL_PATH)
tfidf = joblib.load(TFIDF_PATH)

# Application UI
st.title("Spam SMS Detector")
st.write("Enter an SMS message to check whether it is Spam or Not Spam.")

message = st.text_area("Enter your SMS message")

if st.button("Predict"):
    if message.strip():
        transformed_message = tfidf.transform([message])
        prediction = model.predict(transformed_message)

        if prediction[0] == 1:
            st.error("Spam Message")
        else:
            st.success("Not Spam Message")
    else:
        st.warning("Please enter a message.")
