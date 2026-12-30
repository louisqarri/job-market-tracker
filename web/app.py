from flask import Flask, render_template, request
from load.db import get_connection
from psycopg.rows import dict_row

app = Flask(__name__)
CURRENCY_SYMBOLS = {
    "EUR": "€",
    "SEK": "kr",
    "USD": "$",
    "PLN": "zł",
    "GBP": "£",
    "HUF": "Ft",
    "CHF": "CHF",
    "CZK": "Kč",
    "CAD": "C$",
    }

@app.route("/")
def home():
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:

            count_sql = """
            SELECT COUNT(*) AS total_jobs,
            MAX(loaded_at) AS last_updated
            FROM core.jobs
            """
            cur.execute(count_sql)
            row = cur.fetchone()
            total_jobs = row["total_jobs"]
            last_updated = row["last_updated"]

            conditions = []
            params = []

            select_sql = """
            SELECT
            source,
            company_name,
            job_title,
            location,
            salary_min,
            salary_max,
            currency,
            posted_date,
            job_url,
            remote
            FROM core.jobs\n
            """
            order_sql = """
            ORDER BY posted_date DESC NULLS LAST
            LIMIT 50\n
            """
            q = request.args.get("q", "").strip()
            source = request.args.get("source", "")
            remote = request.args.get("remote")

            if q:
                conditions.append("job_title ILIKE %s")
                params.append(f"%{q}%")
            if source:
                conditions.append("source = %s")
                params.append(source)
            if remote:
                conditions.append("remote = TRUE")

            where_sql = ""
            if conditions:
                where_sql = "WHERE " + " AND ".join(conditions)
                

            final_sql = select_sql + where_sql + order_sql
            jobs = cur.execute(final_sql, params).fetchall()

            count_condition_sql = """
                            SELECT COUNT(*) AS matching_count
                            FROM core.jobs
                            """ + where_sql
            matching_count = cur.execute(count_condition_sql, params).fetchone()["matching_count"]
            
    return render_template("index.html",
                           total_jobs=total_jobs,
                           last_updated=last_updated,
                           jobs=jobs,
                           matching_count=matching_count,
                           q=q,
                           source=source,
                           remote=remote,
                           currency_symbols=CURRENCY_SYMBOLS)
    

if __name__ == "__main__":
    app.run(debug=True)
