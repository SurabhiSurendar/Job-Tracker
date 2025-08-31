import os

# Support .env locally
try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    pass

try:
    from openai import OpenAI
except Exception:
    OpenAI = None

def _get_openai_key():
    """Try env var first, then Streamlit secrets (if available)."""
    key = os.getenv("OPENAI_API_KEY")
    if key:
        return key
    try:
        import streamlit as st
        return st.secrets["OPENAI_API_KEY"]
    except Exception:
        return None

def summarize_jd_to_skills(jd_text: str) -> list[str]:
    """Return ~8 core skills from a JD. Gracefully degrades if key/client missing."""
    api_key = _get_openai_key()

    if not api_key or OpenAI is None:
        # Fallback: naive keyword list
        words = [w.strip(",.:;()[]").lower() for w in jd_text.split()]
        words = [w for w in words if w.isalpha() and 3 <= len(w) <= 18]
        uniq = list(dict.fromkeys(words))
        return (uniq[:8] or ["communication","analytics","python","sql"])

    client = OpenAI(api_key=api_key)
    prompt = f"""Extract 8 concise skills/requirements from this job description.
Return only a comma-separated list (no numbering, no extra text).

JD:
{jd_text}
"""
    try:
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role":"user","content":prompt}],
            temperature=0.2,
        )
        text = resp.choices[0].message.content.strip()
        skills = [s.strip() for s in text.split(",") if s.strip()]
        return (skills[:10] or ["communication","analytics","python","sql"])
    except Exception:
        words = [w.strip(",.:;()[]").lower() for w in jd_text.split()]
        words = [w for w in words if w.isalpha() and 3 <= len(w) <= 18]
        uniq = list(dict.fromkeys(words))
        return (uniq[:8] or ["communication","analytics","python","sql"])