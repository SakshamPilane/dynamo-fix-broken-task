import json
import os
from pathlib import Path

REPORT = "/app/report.json"

# Expected values, computed by hand from the sealed environment/data/access.log fixture
# (6 request lines; IPs {192.168.0.1, 192.168.0.2, 10.0.0.5}; /index.html requested 3x).
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


# Load the agent's report, rejecting a symlinked output path (anti-tamper).
def load_report():
    assert not os.path.islink(REPORT), "report.json must be a real file, not a symlink"
    assert os.path.realpath(REPORT).startswith("/app/"), "report.json must resolve inside /app"
    return json.loads(Path(REPORT).read_text())


def test_report_is_valid_json_object():
    """Criterion 1: /app/report.json exists and parses as a single JSON object."""
    assert isinstance(load_report(), dict)


def test_total_requests():
    """Criterion 2: total_requests equals the number of request lines (6)."""
    assert load_report()["total_requests"] == EXPECTED_TOTAL_REQUESTS


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IPs (3)."""
    assert load_report()["unique_ips"] == EXPECTED_UNIQUE_IPS


def test_top_path():
    """Criterion 4: top_path is the most-requested path (/index.html)."""
    assert load_report()["top_path"] == EXPECTED_TOP_PATH
