import streamlit as st
import joblib

model = joblib.load("spam_sms_detector.pkl")
tfidf = joblib.load("tfidf.pkl")

st.title("Spam SMS Detector")
msg=st.text_area("Enter your sms message",placeholder="Enter your sms message")

if st.button("Submit"):

    if not msg:
        st.error("Please enter an SMS message!")

    if msg:
        # Convert SMS into TF-IDF features
        new_sms_tfidf = tfidf.transform([msg])
    
        # Predict
        prediction = model.predict(new_sms_tfidf)
    
        # Get prediction probability
        probability = model.predict_proba(new_sms_tfidf)

        if prediction[0] == 1:
            st.write("🚨 Result: SPAM")
            st.write(f"Spam Probability: {probability[0][1]:.2%}")
        else:
            st.write("✅ Result: HAM (NON SPAM)")
            st.write(f"Ham Probability: {probability[0][0]:.2%}")