# 📡 DevHire Radar — Live Tech Job Market & Salary Predictor

🔗 **Live Demo:** https://devhire-radar-thamarai.streamlit.app

**DevHire Radar** is an end-to-end data engineering and analytics application built to fetch real-time tech job postings, analyze hiring demand across cities, predict expected annual salaries using Machine Learning, and rank high-demand technical skills using Java data structures.

---

## 🚀 Key Features

- **Live Job Market Ingestion:** Fetches structured JSON job listings via REST APIs with secure `.env` / Streamlit Secrets credential management and automatic fallback data support.
- **Data Cleaning & Exploratory Analysis (EDA):** Cleans missing salary figures and structures raw payloads into analytical DataFrames using Pandas and Plotly.
- **ML Salary Prediction:** Uses a Scikit-Learn Random Forest Regressor trained on location and skill density metrics to estimate expected compensation.
- **Java DSA Skill Ranker:** Processes job descriptions via a dedicated Java engine utilizing `HashMap` and `PriorityQueue` (Max-Heap) to extract and rank the most requested technical skills.
- **Relational SQL Analytics:** Persists normalized company and job posting records in SQLite and executes `JOIN` and `GROUP BY` queries for company-wise hiring insights.

---

## 🛠️ Tech Stack

- **Languages:** Python, Java, SQL
- **Data & Machine Learning:** Pandas, NumPy, Scikit-Learn, Plotly
- **APIs & Web UI:** REST API, Streamlit
- **Core Concepts Applied:** Object-Oriented Programming (OOP), HashMaps, Priority Queues, Relational Database Design (DDL/DML, Joins, Aggregations)

---

## 📁 Project Structure

```text
devhire-radar-/
├── app.py               # Main Streamlit dashboard, ML predictor & SQLite analytics
├── SkillRanker.java     # Java DSA engine using HashMap & PriorityQueue for skill ranking
├── requirements.txt     # Python dependencies for Streamlit Cloud deployment
└── README.md            # Project documentation and setup guide
```

---

## ⚙️ Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd devhire-radar-
   ```

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Compile the Java engine (Optional):**
   ```bash
   javac SkillRanker.java
   ```

4. **Run the Streamlit app:**
   ```bash
   streamlit run app.py
   ```
