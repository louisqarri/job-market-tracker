import requests
import time
from extract.utils import save_to_json

def fetch_arbeitnow_jobs():
    extracted_data = []
    base_url = "https://www.arbeitnow.com/api/job-board-api"
    url = base_url

    try:    
        while True:        
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()

            for job in data.get("data", []):
                slug = job["slug"]
                company_name = job["company_name"]
                title = job["title"]
                description = job["description"]
                remote = job["remote"]
                job_url = job["url"]
                tags = job["tags"]
                job_types = job["job_types"]
                location = job["location"]
                created_at = job["created_at"]

                job_data = {
                    "slug": slug,
                    "company_name": company_name,
                    "title": title,
                    "description": description,
                    "remote": remote,
                    "url": job_url,
                    "tags": tags,
                    "job_types": job_types,
                    "location": location,
                    "created_at": created_at
                    }
                extracted_data.append(job_data)
            time.sleep(2)
            url = data["links"]["next"]
            if not url:
                break

        return extracted_data
    
    except requests.exceptions.RequestException as e:
        raise e
