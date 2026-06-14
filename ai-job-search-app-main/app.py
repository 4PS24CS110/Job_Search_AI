import streamlit as st
import pandas as pd
from scraper import get_jobs
from resume_parser import extract_text
from matcher import match_jobs

st.set_page_config(
    page_title="Smart AI Job Search",
    page_icon="💼",
    layout="wide"
)

# ---------------- SESSION STATE ----------------
if "start" not in st.session_state:
    st.session_state["start"] = False

# ---------------- HOME PAGE ----------------
st.title("💼 Smart AI Job Search App")

st.image(
    "https://cdn-icons-png.flaticon.com/512/3135/3135715.png",
    width=120
)

st.markdown("""
# Smart AI Job Search

### Find Your Dream Job Using AI

Upload your resume and get personalized job recommendations
based on your skills and experience.
""")

if st.button("🚀 Get Started"):
    st.session_state["start"] = True

# ---------------- JOB SEARCH SECTION ----------------
if st.session_state["start"]:

    st.divider()
    st.subheader("🔎 Job Search Panel")

    col1, col2 = st.columns(2)

    with col1:
        job = st.text_input("Enter Job Role", "Data Scientist")

    with col2:
        location = st.text_input("Enter Location", "Bangalore")

    experience = st.selectbox(
        "Experience Level",
        ["Any", "Junior", "Mid", "Senior"]
    )

    uploaded_file = st.file_uploader(
        "Upload Resume (PDF)",
        type=["pdf"]
    )

    if st.button("Search Jobs"):

        jobs = get_jobs(job, location, experience)

        if not jobs:
            st.error("No jobs found")
            st.stop()

        if uploaded_file:
            resume_text = extract_text(uploaded_file)
            jobs = match_jobs(resume_text, jobs)
            st.success("Resume analyzed successfully")

        st.subheader("🎯 Top Job Matches")

        best_score = max([job.get("match_score", 0) for job in jobs]) if jobs else 0

        c1, c2, c3 = st.columns(3)
        c1.metric("Jobs Found", len(jobs))
        c2.metric("Best Match", f"{best_score:.2f}%")
        c3.metric("Location", location)

        st.divider()

        for j in jobs:

            score = j.get("match_score", 0)

            if score >= 40:
                st.success("⭐ Excellent Match")
            elif score >= 20:
                st.info("👍 Good Match")
            else:
                st.warning("⚠ Low Match")

            st.markdown(f"""
            <div style="
                background-color:#111827;
                color:white;
                padding:20px;
                border-radius:15px;
                margin-bottom:15px;
                border:1px solid #374151;
            ">

            <h2>{j.get('title','N/A')}</h2>

            <p>🏢 <b>{j.get('company','N/A')}</b></p>
            <p>📍 {j.get('location','N/A')}</p>
            <p>💰 {j.get('salary','Not Mentioned')}</p>

            <p>🔥 Match Score: <b>{score:.2f}%</b></p>

            <p>🧠 Skills: {', '.join(j.get('matched_skills', []))}</p>

            <p>📝 {j.get('description','No description available')}</p>

            <a href="{j.get('redirect_url','#')}"
               target="_blank"
               style="
                    background:#2563eb;
                    color:white;
                    padding:10px 15px;
                    border-radius:8px;
                    text-decoration:none;
                    font-weight:bold;
               ">
               Apply Here →
            </a>

            </div>
            """, unsafe_allow_html=True)

        st.divider()

        df = pd.DataFrame(jobs)

        st.download_button(
            "📥 Download Jobs CSV",
            df.to_csv(index=False),
            "jobs.csv",
            "text/csv"
        )