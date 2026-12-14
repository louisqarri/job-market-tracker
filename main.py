from extract.arbeitnow import fetch_arbeitnow_jobs
from extract.jobcy import fetch_jobcy_jobs
from extract.utils import save_to_json


if __name__ == "__main__":
    arbeitnow_extracted_data = fetch_arbeitnow_jobs()
    save_to_json(arbeitnow_extracted_data, "arbeitnow")
    jobcy_extracted_data = fetch_jobcy_jobs()
    save_to_json(jobcy_extracted_data, "jobcy")
    