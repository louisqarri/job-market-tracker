from extract.arbeitnow import fetch_arbeitnow_jobs
from extract.jobcy import fetch_jobicy_jobs
from extract.reed import fetch_reed_jobs
from extract.utils import save_to_json

def run_extraction():
    try:
        arbeitnow_extracted_data = fetch_arbeitnow_jobs()
        save_to_json(arbeitnow_extracted_data, "arbeitnow")
    except Exception as e:
        print(f"Arbeitnow failed: {e}")

    try:
        jobicy_extracted_data = fetch_jobicy_jobs()
        save_to_json(jobicy_extracted_data, "jobicy")
    except Exception as e:
        print(f"Jobicy failed: {e}")

    try:
        reed_extracted_data = fetch_reed_jobs(["data engineer", "software engineer"])
        save_to_json(reed_extracted_data, "reed")
    except Exception as e:
        print(f"Reed failed: {e}")

if __name__ == "__main__":
    run_extraction()
