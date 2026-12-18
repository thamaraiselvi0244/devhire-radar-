import os
import json
import sqlite3
import pandas as pd
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

GEMINI_KEY = os.getenv("GEMINI_API_KEY")
DB_NAME = "devhire.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    with open("schema.sql", "r") as f:
        conn.executescript(f.read())
    conn.commit()
    conn.close()

def fetch_and_clean_jobs(role="python developer", location="chennai"):
    init_db()
    records = []

    if GEMINI_KEY:
        try:
            client = genai.Client(api_key=GEMINI_KEY)
            prompt = (
                f"Generate 8 realistic current Indian IT job market records for the role '{role}' in '{location}'. "
                "Return ONLY a JSON list of objects with keys: job_id, title, company, city, salary_min, salary_max, description. "
                "Use real Indian IT companies (Zoho, TCS, Freshworks, Infosys, Cognizant, Wipro, HCL, Accenture). "
                "Salaries must be realistic annual INR numbers (e.g. 450000). Description must list 5 core tech skills."
            )
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json"
                )
            )
            records = json.loads(response.text)
        except Exception as e:
            print("API fallback triggered:", e)

    if not records:
        records = [
            {"job_id": "101", "title": f"Junior {role.title()}", "company": "Zoho", "city": "Chennai", "salary_min": 450000, "salary_max": 650000, "description": "Python Java SQL REST API Git"},
            {"job_id": "102", "title": f"{role.title()}", "company": "TCS", "city": "Coimbatore", "salary_min": 400000, "salary_max": 580000, "description": "Java Spring Boot SQL Docker"},
            {"job_id": "103", "title": f"Backend {role.title()}", "company": "Freshworks", "city": "Chennai", "salary_min": 700000, "salary_max": 950000, "description": "Python AWS SQL React API"},
            {"job_id": "104", "title": f"Full Stack {role.title()}", "company": "Infosys", "city": "Bangalore", "salary_min": 500000, "salary_max": 750000, "description": "Java Python React SQL Cloud"},
            {"job_id": "105", "title": f"Software Engineer - {role.title()}", "company": "Cognizant", "city": "Coimbatore", "salary_min": 420000, "salary_max": 600000, "description": "Python Pandas SQL Linux Git"}
        ]

    df = pd.DataFrame(records)
    df["job_id"] = df["job_id"].astype(str)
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
