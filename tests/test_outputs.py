import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

def load_report():
    assert REPORT_PATH.exists(), "no report.json found"
    with REPORT_PATH.open() as f:
        return json.load(f)


def test_total_requests():
    """Verifies instruction.md success criterion 1: total_requests is the total number of non-empty requests."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Verifies instruction.md success criterion 2: unique_ips is the number of distinct client IP addresses."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Verifies instruction.md success criterion 3: top_path is the most frequently requested path."""
    report = load_report()
    assert report["top_path"] == "/index.html"