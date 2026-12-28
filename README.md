# Job Market Tracker

A daily data pipeline that collects job postings from three job APIs, stores them in PostgreSQL and turns them into one clean, normalized table.

It runs every morning on a small Linux server, and every push to GitHub is tested automatically.

![Tests](https://github.com/louisqarri/job-market-tracker/actions/workflows/tests.yml/badge.svg)

## How it works

```
APIs (Arbeitnow, Jobicy, Reed)
   │  extract/    Python fetches every page from each API
   ▼
data/raw/<source>/<source>_data_YYYY-MM-DD.json
   │  load/       raw JSON inserted as-is
   ▼
PostgreSQL  raw.arbeitnow · raw.jobicy · raw.reed
   │  transform/  SQL cleans and merges the sources
   ▼
PostgreSQL  core.jobs   (one table, one row per job)
```

This is an **ELT** pipeline: the raw data is loaded first, untouched, and all cleaning happens later in SQL inside the database. Because the raw layer keeps everything, the core table can be rebuilt at any time when a cleaning rule changes.

### Extract

Each API paginates in a different way:

| Source | Pagination |
| --- | --- |
| Arbeitnow | follows the `next` link until there is none |
| Jobicy | cursor (`hasMore` + `nextCursor`) |
| Reed | offset (`resultsToTake` + `resultsToSkip`), one search per role, duplicates removed by `jobId` |

All requests use a timeout, and each source runs in its own `try/except`, so one failing API does not stop the others.

### Load

One raw table per source, one column per API field. Types are kept loose on purpose (unusual date formats stay as text, lists are stored as `JSONB`) so a surprise in the data never breaks the load. Each source's own ID is the primary key, and `ON CONFLICT DO NOTHING` skips jobs that are already stored.

### Transform

One SQL file per source fills `core.jobs`. The main cleaning rules:

- every row gets a `source` label, and `(source, job_id)` is unique
- dates become real timestamps: Unix seconds (Arbeitnow), ISO text (Jobicy) and `DD/MM/YYYY` text (Reed)
- a salary of `0` means "unknown" and becomes `NULL`
- columns a source doesn't have are `NULL` (for example, Jobicy is a remote-only board, so `remote` is always `TRUE`)

## Tests and CI

- **pytest**, 7 tests: every transform rule has a test, plus one test for the Reed de-duplication that mocks the API with `monkeypatch`
- tests run against a separate test database
- **GitHub Actions** runs the whole suite on every push, on a fresh Ubuntu machine with its own PostgreSQL

## Running in production

The pipeline runs on a small Ubuntu server:

- scheduled with `cron` every day at 06:00 UTC
- runs as a dedicated user, separate from the admin account
- PostgreSQL is only reachable locally (no password, no open port)
- the firewall only allows SSH

## Project structure

```
job-market-tracker/
├── main.py                 runs extract → load → transform
├── extract/                one file per API + save_to_json
├── load/                   one loader per source + db connection
├── transform/              one .sql file per source + runner
├── sql/                    schema migrations (plain SQL)
│   ├── 001_create_raw.sql
│   └── 002_create_core.sql
├── tests/                  pytest tests + fixtures (conftest.py)
├── .github/workflows/      CI
├── requirements.txt
└── pytest.ini
```

## Run it yourself

**Requirements:** Python 3.14, PostgreSQL, and a free [Reed API key](https://www.reed.co.uk/developers/jobseeker).

```bash
git clone https://github.com/louisqarri/job-market-tracker.git
cd job-market-tracker
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```bash
REED_API_KEY=your_reed_api_key
REED_ROLES=data engineer,software engineer
DATABASE_URL=postgresql://user@localhost:5432/job_market_tracker
TEST_DATABASE_URL=postgresql://user@localhost:5432/job_market_tracker_test
```

Create the databases and tables, then run the pipeline:

```bash
createdb job_market_tracker
psql -d job_market_tracker -f sql/001_create_raw.sql
psql -d job_market_tracker -f sql/002_create_core.sql

python main.py
```

Run the tests (the test database needs the same two SQL files):

```bash
createdb job_market_tracker_test
psql -d job_market_tracker_test -f sql/001_create_raw.sql
psql -d job_market_tracker_test -f sql/002_create_core.sql

pytest
```

## Known data issues and next steps

- some Reed locations are UK postcodes (for example `GU216EB`) → enrich them with a postcode lookup
- Reed salaries come in different periods (yearly, daily, hourly) without saying which
- Arbeitnow descriptions contain HTML
- the same job can appear on more than one board → cross-source de-duplication
- delete raw JSON files older than a few days (the data is already in the database)
- a small Flask page to search the jobs

## Data sources

Job data comes from:

- [Arbeitnow](https://www.arbeitnow.com) Job Board API
- [Jobicy](https://jobicy.com) Remote Jobs API
- [Reed](https://www.reed.co.uk) Jobseeker API

Each job keeps its original URL, linking back to the posting on the source site. All job content belongs to its respective source.

---

Built by Louis Qarri as a personal project.
