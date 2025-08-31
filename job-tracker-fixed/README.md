# 🧭 AI Job & Internship Tracker (Streamlit + SQLite + LLM)

Resilient starter app that won’t crash if secrets are missing. It supports **both** `.env` (local) and `.streamlit/secrets.toml` (local/cloud).

## Quickstart (Local)

```bash
# 1) Create & activate venv (optional)
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
# source .venv/bin/activate

# 2) Install
pip install -r requirements.txt

# 3) Add your OpenAI key (pick ONE approach)

# A) .env (recommended locally)
# Create a file named .env in the project root with this line:
# OPENAI_API_KEY=sk-...your_key...

# B) Streamlit secrets (works locally & cloud)
# Create .streamlit/secrets.toml with:
# OPENAI_API_KEY = "sk-...your_key..."

# 4) Run
streamlit run app.py
```

If no key is provided, the app still runs and the **AI Extract** feature will fall back to a simple keyword parser (no crash).

## Deploy to Streamlit Cloud

1. Push to a public GitHub repo.
2. On Streamlit Cloud → New app → select your repo/branch.
3. In Settings → Secrets, add:
```
OPENAI_API_KEY="sk-...your_key..."
```
4. Deploy.

## Files
- `app.py` — Streamlit UI (loads `.env`, shows key-loaded indicator)
- `llm.py` — Safe key lookup (env then secrets), graceful fallback if missing
- `db.py` — SQLite via SQLAlchemy
- `utils.py` — resume–JD match scoring
- `.streamlit/secrets.example.toml` — example secrets file
- `.gitignore`, `requirements.txt`, `LICENSE`
- `data/.gitkeep` — placeholder for DB