import requests
import time

def fetch_jobicy_jobs():
    extracted_data = []
    base_url = "https://jobicy.com/api/jobs?count=100&geo=europe&order=newest"
    next_cursor = None
    has_more = None

    try:
        while True:
            url = base_url

            if has_more == True:
                url = base_url + "&cursor=" + next_cursor

            response = requests.get(url, timeout=30)
            response.raise_for_status()
            data = response.json()

            for job in data.get("jobs", []):
                job_id = job["id"]
                job_url = job["url"]
                job_slug = job["jobSlug"]
                job_title = job["jobTitle"]
                company_slug = job["companySlug"]
                company_name = job["companyName"]
                company_logo = job.get("companyLogo")
                job_industry = job["jobIndustry"]
                job_type = job["jobType"]
                job_type_slugs = job["jobTypeSlugs"]
                job_level_slugs = job["jobLevelSlugs"]
                job_geo = job["jobGeo"]
                job_level = job["jobLevel"]
                job_excerpt = job["jobExcerpt"]
                job_description = job["jobDescription"]
                pub_date = job["pubDate"]
                expiry_date = job["expiryDate"]
                salary_min = job.get("salaryMin")
                salary_max = job.get("salaryMax")
                salary_currency = job.get("salaryCurrency")
                salary_period = job.get("salaryPeriod")

                job_data = {
                    "id": job_id,
                    "url": job_url,
                    "jobSlug": job_slug,
                    "jobTitle": job_title,
                    "companySlug": company_slug,
                    "companyName": company_name,
                    "companyLogo": company_logo,
                    "jobIndustry": job_industry,
                    "jobType": job_type,
                    "jobTypeSlugs": job_type_slugs,
                    "jobLevelSlugs": job_level_slugs,
                    "jobGeo": job_geo,
                    "jobLevel": job_level,
                    "jobExcerpt": job_excerpt,
                    "jobDescription": job_description,
                    "pubDate": pub_date,
                    "expiryDate": expiry_date,
                    "salaryMin": salary_min,
                    "salaryMax": salary_max,
                    "salaryCurrency": salary_currency,
                    "salaryPeriod": salary_period,
                    }
                extracted_data.append(job_data)

            has_more = data["hasMore"]
            next_cursor = data["nextCursor"]
            if has_more == False:
                break
            time.sleep(1)
        return extracted_data

    except requests.exceptions.RequestException as e:
        raise e
 