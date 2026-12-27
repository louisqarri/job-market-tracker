import requests
import time
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("REED_API_KEY")
REED_API_VERSION = "1.0"

def fetch_reed_jobs(roles):    
    extracted_data = []
    base_url = f"https://www.reed.co.uk/api/{REED_API_VERSION}/search"

    try:
        seen_id = set()
        for role in roles:
            skip = 0
            while True:
                params = {
                    "keywords": role,
                    "resultsToTake": 100,
                    "resultsToSkip": skip,
                    }
                response = requests.get(base_url, auth=(api_key, ""), params=params, timeout=30)
                response.raise_for_status()
                data = response.json()
                total_results = data["totalResults"]

                for job in data.get("results", []):
                    job_data = {
                        "jobId": job["jobId"],
                        "employerId": job.get("employerId"),
                        "employerName": job.get("employerName"),
                        "employerProfileId": job.get("employerProfileId"),
                        "employerProfileName": job.get("employerProfileName"),
                        "jobTitle": job.get("jobTitle"),
                        "locationName": job.get("locationName"),
                        "minimumSalary": job.get("minimumSalary"),
                        "maximumSalary": job.get("maximumSalary"),
                        "currency": job.get("currency"),
                        "expirationDate": job.get("expirationDate"),
                        "date": job.get("date"),
                        "jobDescription": job.get("jobDescription"),
                        "applications": job.get("applications"),
                        "jobUrl": job.get("jobUrl"),
                        }
                    if job_data["jobId"] not in seen_id:
                        extracted_data.append(job_data)
                        seen_id.add(job_data["jobId"])

                if skip + 100 >= total_results:
                    break
                else:
                    skip += 100
                time.sleep(1)

        return extracted_data
    except requests.exceptions.RequestException as e:
        raise e
