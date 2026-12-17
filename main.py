from extract.arbeitnow import fetch_arbeitnow_jobs
from extract.jobicy import fetch_jobicy_jobs
from extract.reed import fetch_reed_jobs
from extract.utils import save_to_json
from load.arbeitnow import load_raw_arbeitnow
from load.jobicy import load_raw_jobicy
from load.reed import load_raw_reed
import logging

def run_extraction():
    try:
        arbeitnow_extracted_data = fetch_arbeitnow_jobs()
        save_to_json(arbeitnow_extracted_data, "arbeitnow")
    except Exception as e:
        logging.error(f"Arbeitnow failed: {e}")

    try:
        jobicy_extracted_data = fetch_jobicy_jobs()
        save_to_json(jobicy_extracted_data, "jobicy")
    except Exception as e:
        logging.error(f"Jobicy failed: {e}")

    try:
        reed_extracted_data = fetch_reed_jobs(["data engineer", "software engineer"])
        save_to_json(reed_extracted_data, "reed")
    except Exception as e:
        logging.error(f"Reed failed: {e}")

def run_raw_load():
    try:
        load_raw_arbeitnow()
    except Exception as e:
        logging.error(f"Arbeitnow raw load failed: {e}")

    try:
        load_raw_jobicy()
    except Exception as e:
        logging.error(f"Jobicy raw load failed: {e}")

    try:
        load_raw_reed()
    except Exception as e:
        logging.error(f"Reed raw load failed: {e}")

if __name__ == "__main__":
    run_extraction()
    run_raw_load()
