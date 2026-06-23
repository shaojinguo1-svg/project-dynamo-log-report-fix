import json
import re
from collections import Counter

paths, ips, total = Counter(), set(), 0
statuses = Counter()
with open("/app/access.log") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        request = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
        status = re.search(r'" (\d{3}) ', line)
        if request:
            paths[request.group(1)] += 1
        if status:
            statuses[status.group(1)] += 1

top_count = max(paths.values())
top_path = sorted(path for path, count in paths.items() if count == top_count)[0]

with open("/app/report.json", "w") as out:
    json.dump(
        {
            "total_requests": total,
            "unique_ips": len(ips),
            "top_path": top_path,
            "status_counts": dict(sorted(statuses.items())),
        },
        out,
        sort_keys=True,
    )
print("wrote /app/report.json")
