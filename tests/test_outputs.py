import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")

LOG_LINE_RE = re.compile(
    r'^(?P<ip>\S+) \S+ \S+ \[[^\]]+\] '
    r'"(?P<method>[A-Z]+) (?P<path>\S+) \S+" (?P<status>\d+) (?P<size>\S+)'
)


def _expected_report():
    """Recompute the ground truth directly from access.log (independent of the agent)."""
    total = 0
    ips = set()
    paths = Counter()
    for line in LOG_PATH.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        m = LOG_LINE_RE.match(line)
        assert m, f"unparsable log line: {line!r}"
        total += 1
        ips.add(m.group("ip"))
        paths[m.group("path")] += 1

    top_path, _ = paths.most_common(1)[0]
    return {"total_requests": total, "unique_ips": len(ips), "top_path": top_path}


def _load_report():
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    return json.loads(REPORT_PATH.read_text())


def test_criterion_1_report_is_valid_json_object():
    """instruction.md #1: /app/report.json exists and is a single valid JSON object."""
    data = _load_report()
    assert isinstance(data, dict), "report.json must contain a JSON object"


def test_criterion_2_total_requests():
    """instruction.md #2: total_requests equals the number of request lines in access.log."""
    expected = _expected_report()["total_requests"]
    data = _load_report()
    assert "total_requests" in data, "report.json missing key 'total_requests'"
    assert data["total_requests"] == expected, (
        f"total_requests: expected {expected}, got {data['total_requests']}"
    )


def test_criterion_3_unique_ips():
    """instruction.md #3: unique_ips equals the number of distinct client IPs in access.log."""
    expected = _expected_report()["unique_ips"]
    data = _load_report()
    assert "unique_ips" in data, "report.json missing key 'unique_ips'"
    assert data["unique_ips"] == expected, (
        f"unique_ips: expected {expected}, got {data['unique_ips']}"
    )


def test_criterion_4_top_path():
    """instruction.md #4: top_path equals the most frequently requested path in access.log."""
    expected = _expected_report()["top_path"]
    data = _load_report()
    assert "top_path" in data, "report.json missing key 'top_path'"
    assert data["top_path"] == expected, (
        f"top_path: expected {expected!r}, got {data['top_path']!r}"
    )
