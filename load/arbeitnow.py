import json
from datetime import date
from pathlib import Path
from load.db import get_connection
from psycopg.types.json import Jsonb
import logging

PROJECT_ROOT = Path(__file__).resolve().parent.parent

def load_raw_arbeitnow():
    file_path = PROJECT_ROOT / "data" / "raw" / "arbeitnow" / f"arbeitnow_data_{date.today()}.json"
    try:
        with open(file_path, "r", encoding="utf-8") as json_file:
            jobs = json.load(json_file)

        sql = """
        INSERT INTO raw.arbeitnow (
        slug, company_name, title,
        description, remote, url,
        tags, job_types, location,
        created_at
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        ON CONFLICT (slug) DO NOTHING
        """

        with get_connection() as conn:
            with conn.cursor() as cur:
                for job in jobs:
                    values = (
                        job["slug"],
                        job["company_name"],
                        job["title"],
                        job["description"],
                        job["remote"],
                        job["url"],
                        Jsonb(job["tags"]),
                        Jsonb(job["job_types"]),
                        job["location"],
                        job["created_at"]
                        )
                    cur.execute(sql, values)
    except Exception as e:
        logging.error(f"Arbeitnow load failed: {e}")
        raise e
