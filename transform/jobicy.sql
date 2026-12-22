INSERT INTO core.jobs (
    source,
    job_id,
    company_name,
    job_title,
    location,
    salary_min,
    salary_max,
    currency,
    salary_period,
    expiration,
    posted_date,
    description,
    job_url,
    remote
)
SELECT
'jobicy',
id::TEXT,
company_name,
job_title,
job_geo,
salary_min,
salary_max,
salary_currency,
salary_period,
expiry_date::TIMESTAMP WITH TIME ZONE,
pub_date::TIMESTAMP WITH TIME ZONE,
job_description,
url,
TRUE
FROM raw.jobicy
ON CONFLICT (source, job_id) DO NOTHING;
