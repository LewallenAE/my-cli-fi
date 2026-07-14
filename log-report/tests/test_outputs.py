import json

def load_report():
    with open("/app/report.json", encoding="utf-8") as report_file:
        return json.load(report_file)


def test_report_schema():
    """Success criterion 1: the output is a JSON object with exactly the required keys."""
    report = load_report()
    assert isinstance(report, dict)
    assert set(report) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests():
    """Success criterion 2: total_requests contains the correct request count."""
    assert load_report()["total_requests"] == 6


def test_unique_ips():
    """Success criterion 3: unique_ips contains the correct distinct client count."""
    assert load_report()["unique_ips"] == 3


def test_top_path():
    """Success criterion 4: top_path identifies the most-requested path."""
    assert load_report()["top_path"] == "/index.html"