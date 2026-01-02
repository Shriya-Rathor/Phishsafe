# Phishsafe

Phishsafe is a small project for phishing detection.

## Quick start

1. Create a virtual environment and install dependencies:

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

2. Run the Streamlit app:

```bash
streamlit run src/app.py
```

## Publish to GitHub

Create a repo on GitHub (via the website or `gh repo create`) and then:

```bash
git remote add origin https://github.com/<your-username>/<repo>.git
git branch -M main
git push -u origin main
```

Or with `gh`:

```bash
gh repo create <repo> --public --source=. --remote=origin --push
```

