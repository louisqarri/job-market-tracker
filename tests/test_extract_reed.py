from extract.reed import fetch_reed_jobs

class FakeResponse:

    def raise_for_status(self):
        pass

    def json(self):
        data = {
            "totalResults": 1,
            "results":
            [{"jobId": 1}]
            }
        return data

def fake_get(*args, **kwargs):
    return FakeResponse()

def test_reed_dedup_same_job_kept_once(monkeypatch):
    monkeypatch.setattr("extract.reed.requests.get", fake_get)
    jobs = fetch_reed_jobs(["data engineer", "software engineer"])
    assert len(jobs) == 1
