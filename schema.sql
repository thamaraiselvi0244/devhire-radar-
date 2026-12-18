CREATE TABLE IF NOT EXISTS companies (
    company_id INTEGER PRIMARY KEY AUTOINCREMENT,
    company_name TEXT UNIQUE NOT NULL
);

CREATE TABLE IF NOT EXISTS job_postings (
    job_id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    city TEXT NOT NULL,
    salary_min REAL,
    salary_max REAL,
    company_id INTEGER,
    fetched_date DATE DEFAULT CURRENT_DATE,
    FOREIGN KEY (company_id) REFERENCES companies(company_id)
);
