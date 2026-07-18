import json
import re
from collections import Counter

log_path = "/app/access.log"
output_path = "/app/report.json"

path_counts = Counter()
ips = set()
total_requests = 0

request_re = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH|OPTIONS) (\S+) HTTP/')

with open(log_path, "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue

        total_requests += 1
        parts = line.split()
        ips.add(parts[0])

        match = request_re.search(line)
        if match:
            path_counts[match.group(1)] += 1

report = {
    "total_requests": total_requests,
    "unique_ips": len(ips),
    "top_path": path_counts.most_common(1)[0][0] if path_counts else "",
}

with open(output_path, "w", encoding="utf-8") as out:
    json.dump(report, out, sort_keys=True)
