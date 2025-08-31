# 🧭 AI Job & Internship Tracker (Streamlit + SQLite + LLM)

A simple, demo‑ready product that lets students track job applications, extract skills from a Job Description using an LLM, and see a quick resume–JD match score. Built to be **shippable in days** and perfect for a **60‑second demo** (e.g., LinkedIn APM application).

## ✨ Features
- Add roles (title, company, link, deadline, status, priority, JD text)
- **AI Extract**: Summarize JD → concise skills list
- **Match Score**: Keyword overlap vs. your pasted resume text (0–100)
- Pipeline list + quick status updates
- Dashboard: totals by status + upcoming deadlines

## 🧱 Tech
- Frontend/App: **Streamlit**
- Database: **SQLite** (via SQLAlchemy)
- LLM: **OpenAI API** (optional; app still runs without it, with a basic fallback)
- Charts: **Altair** (through Streamlit)

## 🚀 Quickstart (Local)
```bash
# 1) Clone
git clone https://github.com/yourname/job-tracker.git
cd job-tracker

# 2) (Optional) Create venv
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate

# 3) Install deps
pip install -r requirements.txt

# 4) (Optional) Set LLM key
# Either export OPENAI_API_KEY in your shell or use Streamlit secrets (see below)

# 5) Run
streamlit run app.py
```

## 🔑 Secrets (LLM)
Two options:

**A) Environment variable**
```bash
export OPENAI_API_KEY="your_key_here"     # Windows PowerShell: $Env:OPENAI_API_KEY="your_key_here"
```

**B) Streamlit secrets**
Create `.streamlit/secrets.toml` (not committed) with:
```toml
OPENAI_API_KEY = "your_key_here"
```

> We include a sample at `.streamlit/secrets.example.toml`. The actual `secrets.toml` is ignored by `.gitignore`.

## ☁️ Deploy to Streamlit Cloud
1. Push to a public GitHub repo.
2. On Streamlit Cloud → **New app** → pick your repo/branch.
3. In **Settings → Secrets**, add:
```
OPENAI_API_KEY="your_key_here"
```
4. Deploy. Share the URL.

## 🗂️ Project Structure
```
job-tracker/
├─ app.py                  # Streamlit UI
├─ db.py                   # DB models & session
├─ llm.py                  # JD → skills extraction (OpenAI; with fallback)
├─ utils.py                # matching logic & helpers
├─ requirements.txt
├─ .gitignore
├─ .streamlit/
│  └─ secrets.example.toml
└─ data/
   └─ .gitkeep
```

## 📹 60‑Second Demo Script (suggested)
- **0–10s (Problem):** “Students juggle dozens of applications; deadlines slip and tailoring is slow.”
- **10–35s (Flow):** Paste JD → **AI Extract** → save role. Show **match score** and quick status update.
- **35–50s (Value):** Dashboard (pipeline + deadlines). “Used by X students; Y roles tracked.”
- **50–60s (You):** “I designed/built this in Streamlit + SQLite + an LLM summarizer. Live link in repo.”

## 📜 License
MIT — feel free to fork and adapt.