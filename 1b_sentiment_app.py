"""Streamlit demo for the sentiment model.  Run: streamlit run 1b_sentiment_app.py"""
import re, joblib, streamlit as st

model = joblib.load("sentiment_model.joblib")

def clean(t):
    t = re.sub(r"<.*?>|http\S+", " ", t.lower())
    return re.sub(r"\s+", " ", re.sub(r"[^a-z\s']", " ", t)).strip()

st.title("Customer Sentiment Analyzer")
text = st.text_area("Paste a review")
if st.button("Analyze") and text.strip():
    st.subheader(f"Prediction: {model.predict([clean(text)])[0]}")
