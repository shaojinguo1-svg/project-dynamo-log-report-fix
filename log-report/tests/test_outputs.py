import json
from pathlib import Path


def load_report():
    path = Path("/app/report.json")
    assert path.exists(), "no report.json found"
    return json.loads(path.read_text())


def test_report_exists():
    """The agent must write /app/report.json."""
    assert Path("/app/report.json").exists(), "no report.json found"


def test_report_schema():
    """The report uses the exact required JSON schema."""
    data = load_report()
    assert set(data) == {"total_requests", "unique_ips", "top_path", "status_counts"}
    assert isinstance(data["total_requests"], int)
    assert isinstance(data["unique_ips"], int)
    assert isinstance(data["top_path"], str)
    assert isinstance(data["status_counts"], dict)


def test_report_values():
    """The report values match the provided access log."""
    data = load_report()
    assert data["total_requests"] == 6
    assert data["unique_ips"] == 3
    assert data["top_path"] == "/index.html"
    assert data["status_counts"] == {"200": 5, "401": 1}
