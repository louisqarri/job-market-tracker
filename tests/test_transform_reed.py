from pathlib import Path
from datetime import date

PROJECT_ROOT = Path(__file__).resolve().parent.parent

def test_reed_zero_salary_become_null(cur):
    # 1. ARRANGE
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


def test_reed_zero_max_salary_become_null(cur):
    insert_sql = """
    INSERT INTO raw.reed (job_id, minimum_salary, maximum_salary)
    VALUES (%s, %s, %s);
    """
    cur.execute(insert_sql, (1,30000,0))

    file_path = PROJECT_ROOT / "transform" / "reed.sql"
    transform_sql = file_path.read_text()
    cur.execute(transform_sql)

    select_sql = """
    SELECT salary_max FROM core.jobs
    WHERE source = 'reed' AND job_id = '1'
    """
    cur.execute(select_sql)
    row = cur.fetchone()

    assert row[0] is None

def test_reed_posted_date_format(cur):
    insert_sql = """
    INSERT INTO raw.reed (job_id, posted_date)
    VALUES (%s, %s)
    """
    cur.execute(insert_sql, (1, "18/12/2026"))

    file_path = PROJECT_ROOT / "transform" / "reed.sql"
    transform_sql = file_path.read_text()
    cur.execute(transform_sql)

    select_sql = """
    SELECT posted_date
    FROM core.jobs
    WHERE source = 'reed' AND job_id = '1'
    """
    cur.execute(select_sql)
    row = cur.fetchone()
    assert row[0].date() == date(2026, 12, 18)

def test_reed_expiration_date_format(cur):
    insert_sql = """
    INSERT INTO raw.reed (job_id, expiration_date)
    VALUES (%s, %s)
    """
    cur.execute(insert_sql, (1, "18/12/2026"))

    file_path = PROJECT_ROOT / "transform" / "reed.sql"
    transform_sql = file_path.read_text()
    cur.execute(transform_sql)

    select_sql = """
    SELECT expiration
    FROM core.jobs
    WHERE source = 'reed' AND job_id = '1'
    """
    cur.execute(select_sql)
    row = cur.fetchone()
    assert row[0].date() == date(2026, 12, 18)
