import json

EXPECTED = {
    "total_requests": 6,
    "unique_ips": 3,
    "top_path": "/index.html",
}

def test_total_requests():
    """Success Criterion 1: total_requests is correct."""
    with open("/app/report.json") as f:
        report = json.load(f)
    assert report["total_requests"] == EXPECTED["total_requests"]

def test_unique_ips():
    """Success Criterion 2: unique_ips is correct."""
    with open("/app/report.json") as f:
        report = json.load(f)
    assert report["unique_ips"] == EXPECTED["unique_ips"]

def test_top_path():
    """Success Criterion 3: top_path is correct."""
    with open("/app/report.json") as f:
        report = json.load(f)
    assert report["top_path"] == EXPECTED["top_path"]