import joblib
import re
import nltk
from pathlib import Path

nltk.download("stopwords")
from nltk.corpus import stopwords

# Compute project-relative model paths (avoids CWD issues)
project_root = Path(__file__).resolve().parent.parent
model_dir = project_root / "model"
model = joblib.load(str(model_dir / "phishsafe_model.pkl"))
vectorizer = joblib.load(str(model_dir / "vectorizer.pkl"))

def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-zA-Z]", " ", text)
    words = text.split()
    words = [w for w in words if w not in stopwords.words("english")]
    return " ".join(words)

print("🛡️ PhishSafe is running...")
print("Type 'exit' to stop\n")

while True:
    msg = input("Enter message: ")

    if msg.lower() == "exit":
        print("Goodbye 👋")
        break

    msg_clean = clean_text(msg)
    msg_vec = vectorizer.transform([msg_clean])
    prediction = model.predict(msg_vec)

    if prediction[0] == 1:
        print("🚫 SPAM / PHISHING message detected\n")
    else:
        print("✅ SAFE message\n")
