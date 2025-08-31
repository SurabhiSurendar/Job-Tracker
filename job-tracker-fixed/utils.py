import re

COMMON_SKILLS = {
    "python","sql","r","tableau","power bi","excel","aws","gcp","azure",
    "java","rest","apis","docker","kubernetes","openshift","git","jira",
    "agile","scrum","product","roadmap","user research","analytics",
    "ml","llm","prompting","dashboards","etl","metrics","communication"
}

def tokenize(text: str) -> set[str]:
    tokens = set(re.findall(r"[A-Za-z][A-Za-z\+\#\.\-]*", text.lower()))
    return tokens

def score_match(jd_skills: list[str], resume_text: str) -> int:
    r_tok = tokenize(resume_text or "")
    jd_tokens = set()
    for s in jd_skills:
        jd_tokens |= tokenize(s)
    overlap = (jd_tokens & r_tok) | (jd_tokens & COMMON_SKILLS)
    score = 0 if not jd_tokens else int(100 * len(overlap) / max(1, len(jd_tokens)))
    return min(100, max(0, score))