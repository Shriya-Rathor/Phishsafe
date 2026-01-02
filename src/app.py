import streamlit as st
import joblib
import re
import nltk
from pathlib import Path

nltk.download("stopwords")
from nltk.corpus import stopwords

# Load model & vectorizer safely
project_root = Path(__file__).resolve().parent.parent
model_dir = project_root / "model"

model = joblib.load(model_dir / "phishsafe_model.pkl")
vectorizer = joblib.load(model_dir / "vectorizer.pkl")

# Text cleaning function
def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-zA-Z]", " ", text)
    words = text.split()
    words = [w for w in words if w not in stopwords.words("english")]
    return " ".join(words)


st.set_page_config(page_title="PhishSafe", page_icon="🛡️")

st.title("🛡️ PhishSafe")
st.subheader("Smart Spam & Phishing Message Detector")

st.write("Paste a message below to check whether it is **SAFE** or **SPAM / PHISHING**.")

message = st.text_area("📩 Enter message", height=150)

if st.button("🔍 Check Message"):
    if message.strip() == "":
        st.warning("Please enter a message.")
    else:
        cleaned = clean_text(message)
        vector = vectorizer.transform([cleaned])
        prediction = model.predict(vector)

        if prediction[0] == 1:
            st.error("🚫 SPAM / PHISHING message detected")
        else:
            st.success("✅ This message is SAFE")

st.markdown("---")
st.caption("PhishSafe | Python • Machine Learning • NLP")
