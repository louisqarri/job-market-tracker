from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

def test_jobicy_remote_job_true(cur):
    insert_sql = """
    INSERT INTO raw.jobicy (id)
    VALUES (%s)
    """
    cur.execute(insert_sql, (1,))

    file_path = PROJECT_ROOT / "transform" / "jobicy.sql"
    transform_sql = file_path.read_text()
    cur.execute(transform_sql)

    select_sql = """
    SELECT remote FROM core.jobs
    WHERE source = 'jobicy' AND job_id = '1'
    """
    cur.execute(select_sql)
    row = cur.fetchone()
    assert row[0] is True
