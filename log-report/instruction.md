Read the Apache-style access log at /app/access.log and write a JSON report to /app/report.json. The report must be a JSON object with exactly these keys:

- "total_requests": the number of non-empty log lines.
- "unique_ips": the number of distinct client IP addresses, where the client IP is the first whitespace-delimited field on each log line.
- "top_path": the request path with the highest request count, parsed from the quoted HTTP request field. If multiple paths tie, choose the lexicographically smallest path.
- "status_counts": an object mapping each HTTP status code string to its request count.

For the provided log, count every non-empty line exactly once. Do not modify /app/access.log.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
