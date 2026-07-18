Analyze the Apache-style access log at /app/access.log and create a JSON summary report at /app/report.json.

The report must be a single JSON object with exactly these keys:

1. "total_requests": the number of non-empty log lines in /app/access.log.
2. "unique_ips": the number of distinct client IP addresses, using the first whitespace-separated field on each non-empty log line.
3. "top_path": the request path that appears most often in the quoted HTTP request section of the log line.

For the provided log, request paths are the path portion after the HTTP method, such as /index.html or /api/login.

Write only the JSON report to /app/report.json. Do not write a plain-text summary.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
