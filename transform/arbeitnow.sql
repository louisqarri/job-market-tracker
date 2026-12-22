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
'arbeitnow',
slug,
company_name, 
title, 
location,
NULL,
NULL,
NULL,
NULL,
NULL,
TO_TIMESTAMP(created_at),
description,
url,
remote
FROM raw.arbeitnow
ON CONFLICT (source, job_id) DO NOTHING;
