import json
from datetime import date
from pathlib import Path
from load.db import get_connection
from psycopg.types.json import Jsonb
import logging

PROJECT_ROOT = Path(__file__).resolve().parent.parent

def load_raw_jobicy():
    file_path = PROJECT_ROOT / "data" / "raw" / "jobicy" / f"jobicy_data_{date.today()}.json"
    try:    
        with open(file_path, "r", encoding="utf-8") as json_file:
            jobs = json.load(json_file)

        sql = """
        INSERT INTO raw.jobicy (
        id, url, job_slug, job_title,
        company_slug, company_name, company_logo,
        job_industry, job_type, job_type_slugs, job_level_slugs,
        job_geo, job_level, job_excerpt, job_description,
        pub_date, expiry_date,
        salary_min, salary_max, salary_currency, salary_period
        )
        VALUES (
        %s, %s, %s, %s, %s, %s, %s, %s, %s, %s,
        %s, %s, %s, %s, %s, %s, %s, %s, %s, %s,
        %s
        )
        ON CONFLICT (id) DO NOTHING
        """

        with get_connection() as conn:
            with conn.cursor() as cur:
                for job in jobs:
                    values = (
                        job["id"],
                        job["url"],
                        job["jobSlug"],
                        job["jobTitle"],
                        job["companySlug"],
                        job["companyName"],
                        job["companyLogo"],
                        Jsonb(job["jobIndustry"]),
                        Jsonb(job["jobType"]),
                        Jsonb(job["jobTypeSlugs"]),
                        Jsonb(job["jobLevelSlugs"]),
                        job["jobGeo"],
                        job["jobLevel"],
                        job["jobExcerpt"],
                        job["jobDescription"],
                        job["pubDate"],
                        job["expiryDate"],
                        job["salaryMin"],
                        job["salaryMax"],
                        job["salaryCurrency"],
                        job["salaryPeriod"],
                        )
                    cur.execute(sql, values)
    except Exception as e:
        logging.error(f"Jobcy load failed: {e}")
        raise e
