import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def load_report():
    with REPORT_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def test_report_exists():
    """The agent wrote the JSON report to /app/report.json."""
    assert REPORT_PATH.exists(), "missing /app/report.json"


def test_report_is_valid_json_object():
    """The report is valid JSON and the top-level value is an object."""
    report = load_report()
    assert isinstance(report, dict), "report must be a JSON object"


def test_report_has_exact_required_keys():
    """The report contains exactly the required summary fields."""
    report = load_report()
    assert set(report.keys()) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }


def test_report_values_are_correct():
    """The report values match the provided /app/access.log contents."""
    report = load_report()

    assert report["total_requests"] == 6
    assert report["unique_ips"] == 3
    assert report["top_path"] == "/index.html"
