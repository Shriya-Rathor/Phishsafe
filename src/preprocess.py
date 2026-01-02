import pandas as pd
import re
import nltk
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score

nltk.download("stopwords")
from nltk.corpus import stopwords

# Compute project-relative paths
project_root = Path(__file__).resolve().parent.parent
data_path = project_root / "data" / "spam.csv"
model_dir = project_root / "model"

# Load dataset
if not data_path.exists():
    raise FileNotFoundError(f"Dataset not found at {data_path!s}")

data = pd.read_csv(str(data_path), encoding="latin-1")

data.columns = ["message", "label"]

# Clean text
def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-zA-Z]", " ", text)
    words = text.split()
    words = [w for w in words if w not in stopwords.words("english")]
    return " ".join(words)

data["clean_message"] = data["message"].apply(clean_text)

# TF-IDF
vectorizer = TfidfVectorizer(max_features=3000)
X = vectorizer.fit_transform(data["clean_message"])
y = data["label"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = MultinomialNB()
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, y_pred)
print("Model Accuracy:", accuracy)

import joblib

# Ensure model directory exists, then save model and vectorizer
model_dir.mkdir(parents=True, exist_ok=True)
model_path = model_dir / "phishsafe_model.pkl"
vectorizer_path = model_dir / "vectorizer.pkl"

joblib.dump(model, str(model_path))
joblib.dump(vectorizer, str(vectorizer_path))

print("Model and vectorizer saved successfully to", model_dir)
