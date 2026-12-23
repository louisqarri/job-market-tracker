import os
from dotenv import load_dotenv
import psycopg
from pathlib import Path

load_dotenv()
PROJECT_ROOT = Path(__file__).resolve().parent.parent

def get_test_connection():
    test_database_url = os.getenv("TEST_DATABASE_URL")
    conn = psycopg.connect(test_database_url)
    return conn        

def test_reed_zero_salary_become_null():
    # 1. ARRANGE
    with get_test_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("TRUNCATE raw.reed, core.jobs;")

            insert_sql = """
            INSERT INTO raw.reed (job_id, minimum_salary)
            VALUES (%s, %s);
            """
            cur.execute(insert_sql, (1,0))

            # 2. ACT
            file_path = PROJECT_ROOT / "transform" / "reed.sql"
            transform_sql = file_path.read_text()
            cur.execute(transform_sql)

            # 3. ASSERT
            select_sql = """
            SELECT salary_min FROM core.jobs
            WHERE source = 'reed' AND job_id = '1'
            """
            cur.execute(select_sql)
            row = cur.fetchone()

            assert row[0] is None


def test_reed_zero_max_salary_become_null():
    # 1. ARRANGE
    with get_test_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("TRUNCATE raw.reed, core.jobs;")

            insert_sql = """
            INSERT INTO raw.reed (job_id, minimum_salary, maximum_salary)
            VALUES (%s, %s, %s);
            """
            cur.execute(insert_sql, (1,30000,0))

            # 2. ACT
            file_path = PROJECT_ROOT / "transform" / "reed.sql"
            transform_sql = file_path.read_text()
            cur.execute(transform_sql)

            # 3. ASSERT
            select_sql = """
            SELECT salary_max FROM core.jobs
            WHERE source = 'reed' AND job_id = '1'
            """
            cur.execute(select_sql)
            row = cur.fetchone()

            assert row[0] is None
