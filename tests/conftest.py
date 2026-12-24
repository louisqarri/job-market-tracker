import os
from dotenv import load_dotenv
import psycopg
import pytest

load_dotenv()

def get_test_connection():
    test_database_url = os.getenv("TEST_DATABASE_URL")
    conn = psycopg.connect(test_database_url)
    return conn

@pytest.fixture
def cur():
    with get_test_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("TRUNCATE raw.reed, raw.arbeitnow, raw.jobicy, core.jobs;")
            yield cur
