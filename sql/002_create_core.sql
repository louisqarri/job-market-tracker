-- Creates the core schema and the core table (one per all sources)

CREATE SCHEMA IF NOT EXISTS core;

CREATE TABLE IF NOT EXISTS core.jobs (
    id SERIAL PRIMARY KEY,
    source TEXT NOT NULL,
    job_id TEXT NOT NULL,
    company_name TEXT,
    job_title TEXT,
    location TEXT,
    salary_min NUMERIC,
    salary_max NUMERIC,
    currency TEXT,
    salary_period TEXT,
    expiration TIMESTAMP,
    posted_date TIMESTAMP,
    description TEXT,
    job_url TEXT,
    remote BOOLEAN,
    loaded_at TIMESTAMP DEFAULT NOW(),
    UNIQUE (source, job_id)
);
