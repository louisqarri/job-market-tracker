-- Creates the raw schema and the raw tables (one per source)

CREATE SCHEMA IF NOT EXISTS raw;

CREATE TABLE IF NOT EXISTS raw.arbeitnow (
    slug TEXT PRIMARY KEY,
    company_name TEXT,
    title TEXT,
    description TEXT,
    remote BOOLEAN,
    url TEXT,
    tags JSONB,
    job_types JSONB,
    location TEXT,
    created_at BIGINT,
    loaded_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS raw.jobicy (
    id BIGINT PRIMARY KEY,
    url TEXT,
    job_slug TEXT,
    job_title TEXT,
    company_slug TEXT,
    company_name TEXT,
    company_logo TEXT,
    job_industry JSONB,
    job_type JSONB,
    job_type_slugs JSONB,
    job_level_slugs JSONB,
    job_geo TEXT,
    job_level TEXT,
    job_excerpt TEXT,
    job_description TEXT,
    pub_date TEXT,
    expiry_date TEXT,
    salary_min NUMERIC,
    salary_max NUMERIC,
    salary_currency TEXT,
    salary_period TEXT,
    loaded_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS raw.reed (
    job_id BIGINT PRIMARY KEY,
    employer_id BIGINT,
    employer_name TEXT,
    employer_profile_id BIGINT,
    employer_profile_name TEXT,
    job_title TEXT,
    location_name TEXT,
    minimum_salary NUMERIC,
    maximum_salary NUMERIC,
    currency TEXT,
    expiration_date TEXT,
    posted_date TEXT,
    job_description TEXT,
    applications INTEGER,
    job_url TEXT,
    loaded_at TIMESTAMP DEFAULT NOW()
);
