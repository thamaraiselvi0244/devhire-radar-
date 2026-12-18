import subprocess
import sqlite3
import pandas as pd
import plotly.express as px
import streamlit as st
from api_collector import fetch_and_clean_jobs
from salary_model import predict_salary

st.set_page_config(page_title="DevHire Radar", layout="wide")
st.title("📡 DevHire Radar — Live Tech Job & Salary Analyzer")
st.caption("Powered by REST API, Pandas, Random Forest ML, Java DSA & SQL")

with st.sidebar:
    st.header("Search Filters")
    role = st.text_input("Target Role", "python developer")
    location = st.text_input("City", "chennai")
    skill_count = st.slider("Your Known Tech Skills Count", 1, 10, 5)
    run_btn = st.button("Fetch Live Market Data")

if run_btn or "jobs_df" not in st.session_state:
    st.session_state["jobs_df"] = fetch_and_clean_jobs(role, location)

df = st.session_state["jobs_df"]

col1, col2, col3 = st.columns(3)
est_salary = predict_salary(df, location.title(), skill_count)
col1.metric("Jobs Analyzed", len(df))
col2.metric("Predicted Annual Salary (ML)", f"₹ {est_salary:,.0f}")
col3.metric("Top Hiring City", df["city"].mode()[0])

st.subheader("📊 Salary Distribution by Company")
fig = px.bar(df, x="company", y="salary_max", color="city", title="Max Offered Salary (INR)")
st.plotly_chart(fig, use_container_width=True)

st.subheader("☕ Java DSA Skill Ranker Output")
if st.button("Run Java SkillRanker Engine"):
    subprocess.run(["javac", "SkillRanker.java"], check=True)
    result = subprocess.run(["java", "SkillRanker"], capture_output=True, text=True)
    st.code(result.stdout)

st.subheader("🗄️ Live SQL Join Report (Company Analytics)")
conn = sqlite3.connect("devhire.db")
sql_report = pd.read_sql_query("""
    SELECT c.company_name AS Company, COUNT(j.job_id) AS Openings, ROUND(AVG(j.salary_max), 0) AS Avg_Max_Salary
    FROM job_postings j
    JOIN companies c ON j.company_id = c.company_id
    GROUP BY c.company_name
    ORDER BY Avg_Max_Salary DESC
""", conn)
conn.close()
st.dataframe(sql_report, use_container_width=True)
