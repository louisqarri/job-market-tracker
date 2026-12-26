from pathlib import Path
from datetime import date

PROJECT_ROOT = Path(__file__).resolve().parent.parent

def test_arbeitnow_created_at_format(cur):
    insert_sql = """
    INSERT INTO raw.arbeitnow (slug, created_at)
    VALUES (%s, %s)
    """
    cur.execute(insert_sql, ("test-job",1797336000))

    file_path = PROJECT_ROOT / "transform" / "arbeitnow.sql"
    transform_sql = file_path.read_text()
    cur.execute(transform_sql)

    select_sql = """
    SELECT posted_date
    FROM core.jobs
    WHERE source = 'arbeitnow' AND job_id = 'test-job'
    """
    cur.execute(select_sql)
    row = cur.fetchone()
    assert row[0].date() == date(2026, 12, 15)
