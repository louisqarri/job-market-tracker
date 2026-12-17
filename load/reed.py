import json
from datetime import date
from pathlib import Path
from load.db import get_connection
import logging

PROJECT_ROOT = Path(__file__).resolve().parent.parent

def load_raw_reed():
    file_path = PROJECT_ROOT / "data" / "raw" / "reed" / f"reed_data_{date.today()}.json"
    try:
        with open(file_path, "r", encoding="utf-8") as json_file:
            jobs = json.load(json_file)

        sql = """
        INSERT INTO raw.reed (
        job_id, employer_id, employer_name,
        employer_profile_id, employer_profile_name,
        job_title, location_name,
        minimum_salary, maximum_salary, currency,
        expiration_date, posted_date,
        job_description, applications, job_url
        )
        VALUES (
        %s, %s, %s, %s, %s, %s, %s, %s, %s, %s,
        %s, %s, %s, %s, %s
        )
        ON CONFLICT (job_id) DO NOTHING
        """

        with get_connection() as conn:
            with conn.cursor() as cur:
                for job in jobs:
                    values = (
                        job["jobId"],
                        job["employerId"],
                        job["employerName"],
                        job["employerProfileId"],
                        job["employerProfileName"],
                        job["jobTitle"],
                        job["locationName"],
                        job["minimumSalary"],
                        job["maximumSalary"],
                        job["currency"],
                        job["expirationDate"],
                        job["date"],
                        job["jobDescription"],
                        job["applications"],
                        job["jobUrl"],
                        )
                    cur.execute(sql, values)
    except Exception as e:
        logging.error(f"Reed load failed: {e}")
        raise e
