import os
import streamlit as st
from datetime import date
import pandas as pd

# Load .env if present
try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    pass

from db import init_db, get_session, Application
from utils import score_match
from llm import summarize_jd_to_skills

st.set_page_config(page_title="Career Companion", page_icon="🧭", layout="wide")
init_db()

st.title("🧭 AI Job & Internship Tracker")

# Sidebar: key status + resume text
with st.sidebar:
    loaded = bool(os.getenv("OPENAI_API_KEY"))
    try:
        loaded = loaded or bool(st.secrets["OPENAI_API_KEY"])
    except Exception:
        pass
    st.write("🔐 LLM key loaded:", "✅" if loaded else "❌")

    st.header("Your Resume (for matching)")
    resume_text = st.text_area(
        "Paste plaintext resume (temporary, not stored)",
        height=200,
        placeholder="Paste your resume here for keyword matching..."
    )
    st.caption("Tip: Keep a version with your core skills.")

# --- Add Job ---
st.subheader("Add a Job")
with st.form("add_job"):
    c1, c2, c3 = st.columns([1,1,1])
    with c1:
        title = st.text_input("Role Title*", "")
        company = st.text_input("Company*", "")
        location = st.text_input("Location", "")
    with c2:
        source_url = st.text_input("Job Link", "")
        try:
            deadline = st.date_input("Deadline (optional)", value=date.today())
        except Exception:
            deadline = None
        priority = st.selectbox("Priority", ["H","M","L"], index=1)
    with c3:
        status = st.selectbox("Status", ["Saved","Applied","OA","Interview","Offer","Rejected"], index=0)
    jd_text = st.text_area("Job Description (paste)", height=160)
    submitted = st.form_submit_button("Save Job")

    if submitted:
        if not title or not company:
            st.error("Please fill in at least Title and Company.")
        else:
            sess = get_session()
            app = Application(
                title=title, company=company, location=location,
                source_url=source_url, deadline=deadline, priority=priority,
                status=status, jd_text=jd_text
            )
            sess.add(app); sess.commit()
            st.success("Saved ✅")

st.divider()

# --- List & Filters ---
st.subheader("Your Pipeline")
fc1, fc2, fc3, fc4 = st.columns([1,1,1,1])
with fc1:
    f_status = st.selectbox("Filter by status", ["All","Saved","Applied","OA","Interview","Offer","Rejected"], index=0)
with fc2:
    sort_by = st.selectbox("Sort by", ["deadline","created_at","company","title"], index=0)
with fc3:
    search = st.text_input("Search (title/company)")
with fc4:
    st.write("")

# Fetch
sess = get_session()
q = sess.query(Application)
if f_status != "All":
    q = q.filter(Application.status == f_status)
if search:
    s = f"%{search}%"
    q = q.filter((Application.title.like(s)) | (Application.company.like(s)))
q = q.order_by(getattr(Application, sort_by).asc())
rows = q.all()

# Table-ish view
data = []
for r in rows:
    data.append({
        "id": r.id, "title": r.title, "company": r.company, "status": r.status,
        "deadline": r.deadline, "priority": r.priority, "match": r.resume_match, "link": r.source_url
    })
df = pd.DataFrame(data)
st.dataframe(df, use_container_width=True)

# Quick actions
st.caption("Select an application by ID to update or analyze:")
colA, colB, colC, colD = st.columns([1,1,1,2])
with colA:
    sel_id = st.number_input("ID", min_value=0, step=1, value=0)
with colB:
    new_status = st.selectbox("New status", ["Saved","Applied","OA","Interview","Offer","Rejected"], index=0, key="update_status")
with colC:
    if st.button("Update Status"):
        if sel_id:
            obj = sess.get(Application, int(sel_id))
            if obj:
                obj.status = new_status
                sess.commit()
                st.success("Status updated ✅")
            else:
                st.error("No record with that ID.")
        else:
            st.error("Enter a valid ID.")

st.divider()

# --- JD -> Skills & Match ---
st.subheader("AI Assist: Extract Skills & Score Match")
c1, c2 = st.columns([1,1])
with c1:
    sel_id2 = st.number_input("Application ID", min_value=0, step=1, value=0, key="aid2")
    if st.button("Extract Skills from JD"):
        if sel_id2:
            obj = sess.get(Application, int(sel_id2))
            if obj and (obj.jd_text or "").strip():
                skills = summarize_jd_to_skills(obj.jd_text)
                obj.jd_skills = ", ".join(skills)
                obj.resume_match = score_match(skills, resume_text or "")
                sess.commit()
                st.success("Skills extracted + match scored ✅")
            else:
                st.error("No JD text found for this application.")
        else:
            st.error("Enter a valid ID.")
with c2:
    if sel_id2:
        obj = sess.get(Application, int(sel_id2))
        if obj:
            st.write("**JD Skills:**")
            st.write(obj.jd_skills or "—")
            st.metric("Resume Match", f"{obj.resume_match}%")

st.divider()

# --- Dashboard ---
st.subheader("Dashboard")
tot = len(rows)
by_status = df["status"].value_counts() if not df.empty else {}
m1,m2,m3,m4 = st.columns(4)
m1.metric("Total roles", tot)
m2.metric("Applied", int(by_status.get("Applied",0)))
m3.metric("Interviews", int(by_status.get("Interview",0)))
m4.metric("Offers", int(by_status.get("Offer",0)))

if not df.empty and "deadline" in df:
    dl = df.dropna(subset=["deadline"]).sort_values("deadline")
    st.caption("Upcoming deadlines")
    st.dataframe(dl[["id","title","company","deadline","priority"]].head(10), use_container_width=True)

st.caption("Tip: Use the **Save Job → AI Extract → Update Status** flow for a smooth 60-second demo.")