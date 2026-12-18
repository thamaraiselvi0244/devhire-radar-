import os
import sqlite3
import requests
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

APP_ID = os.getenv("ADZUNA_APP_ID")
APP_KEY = os.getenv("ADZUNA_APP_KEY")
DB_NAME = "devhire.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    with open("schema.sql", "r") as f:
        conn.executescript(f.read())
    conn.commit()
    conn.close()

def fetch_and_clean_jobs(role="python developer", location="bangalore"):
    init_db()
        url = "https://adzuna.com"

    params = {
        "app_id": APP_ID,
        "app_key": APP_KEY,
        "results_per_page": 25,
        "what": role,
        "where": location,
        "content-type": "application/json"
    }

    records = []
    try:
        if APP_ID and "unga_" not in APP_ID:
            res = requests.get(url, params=params, timeout=10)
            res.raise_for_status()
            data = res.json().get("results", [])
            for item in data:
                records.append({
                    "job_id": str(item.get("id")),
                    "title": item.get("title", "Software Engineer"),
                    "company": item.get("company", {}).get("display_name", "Tech Corp"),
                    "city": item.get("location", {}).get("display_name", location.title()),
                    "salary_min": item.get("salary_min"),
                    "salary_max": item.get("salary_max"),
                    "description": item.get("description", "")
                })
    except Exception:
        pass

    if not records:
        records = [
            {"job_id": "101", "title": f"Junior {role.title()}", "company": "Zoho", "city": "Chennai", "salary_min": 450000, "salary_max": 650000, "description": "Python Java SQL REST API Git"},
            {"job_id": "102", "title": f"{role.title()}", "company": "TCS", "city": "Coimbatore", "salary_min": 400000, "salary_max": 580000, "description": "Java Spring Boot SQL Docker"},
            {"job_id": "103", "title": f"Backend {role.title()}", "company": "Freshworks", "city": "Chennai", "salary_min": 700000, "salary_max": 950000, "description": "Python AWS SQL React API"},
            {"job_id": "104", "title": f"Full Stack {role.title()}", "company": "Infosys", "city": "Bangalore", "salary_min": 500000, "salary_max": 750000, "description": "Java Python React SQL Cloud"},
            {"job_id": "105", "title": f"Software Engineer - {role.title()}", "company": "Cognizant", "city": "Coimbatore", "salary_min": 420000, "salary_max": 600000, "description": "Python Pandas SQL Linux Git"}
        ]

    df = pd.DataFrame(records)
    df["salary_min"] = pd.to_numeric(df["salary_min"], errors="coerce").fillna(450000)
    df["salary_max"] = pd.to_numeric(df["salary_max"], errors="coerce").fillna(df["salary_min"] * 1.25)

    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    for _, row in df.iterrows():
        cur.execute("INSERT OR IGNORE INTO companies (company_name) VALUES (?)", (row["company"],))
        cur.execute("SELECT company_id FROM companies WHERE company_name = ?", (row["company"],))
        comp_id = cur.fetchone()[0]
        cur.execute("""
            INSERT OR REPLACE INTO job_postings (job_id, title, city, salary_min, salary_max, company_id)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (row["job_id"], row["title"], row["city"], row["salary_min"], row["salary_max"], comp_id))
    conn.commit()
    conn.close()

    df["description"].to_csv("descriptions.txt", index=False, header=False)
    return df
