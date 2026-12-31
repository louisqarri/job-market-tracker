from extract.arbeitnow import fetch_arbeitnow_jobs
from extract.jobicy import fetch_jobicy_jobs
from extract.reed import fetch_reed_jobs
from extract.utils import save_to_json, delete_old_json
from load.arbeitnow import load_raw_arbeitnow
from load.jobicy import load_raw_jobicy
from load.reed import load_raw_reed
from transform.run import run_sql_file
import logging
import os
from dotenv import load_dotenv

load_dotenv()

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
        roles = os.getenv("REED_ROLES").split(",")
        reed_extracted_data = fetch_reed_jobs(roles)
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

def run_transform():
    try:
        run_sql_file("arbeitnow.sql")
    except Exception as e:
        logging.error(f"Arbeitnow transform failed: {e}")

    try:
        run_sql_file("jobicy.sql")
    except Exception as e:
        logging.error(f"Jobicy transform failed: {e}")

    try:
        run_sql_file("reed.sql")
    except Exception as e:
        logging.error(f"Reed transform failed: {e}")

def clean_data_folder():
    try:
        delete_old_json("arbeitnow")
    except Exception as e:
        logging.error(f"Arbeitnow json data clean failed: {e}")

    try:
        delete_old_json("jobicy")
    except Exception as e:
        logging.error(f"Jobicy json data clean failed: {e}")

    try:
        delete_old_json("reed")
    except Exception as e:
        logging.error(f"Reed json data clean failed: {e}")

if __name__ == "__main__":
    run_extraction()
    run_raw_load()
    run_transform()
    clean_data_folder()
