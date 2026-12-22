from pathlib import Path
from load.db import get_connection

PROJECT_ROOT = Path(__file__).resolve().parent.parent

def run_sql_file(file_name):
    file_path = PROJECT_ROOT / "transform" / file_name
    sql = file_path.read_text()

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql)
