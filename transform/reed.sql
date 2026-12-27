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
'reed',
job_id::TEXT,
employer_name,
job_title,
location_name,
minimum_salary, --NULLIF(minimum_salary, 0),
NULLIF(maximum_salary, 0),
currency,
NULL,
TO_TIMESTAMP(expiration_date, 'DD/MM/YYYY'),
TO_TIMESTAMP(posted_date, 'DD/MM/YYYY'),
job_description,
job_url,
NULL
FROM raw.reed
ON CONFLICT (source, job_id) DO NOTHING;
