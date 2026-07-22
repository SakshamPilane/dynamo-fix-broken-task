import json
import re
from collections import Counter


def build_report(log_path):
    paths, ips, total = Counter(), set(), 0
    with open(log_path) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH|OPTIONS) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
    top_count = max(paths.values())
    top_path = min(p for p, c in paths.items() if c == top_count)
    return {"total_requests": total, "unique_ips": len(ips), "top_path": top_path}


report = build_report("/app/access.log")
with open("/app/report.json", "w") as out:
    json.dump(report, out)
print("wrote /app/report.json")
