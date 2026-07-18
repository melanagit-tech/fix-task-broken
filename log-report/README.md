# Log Report Task

This task asks the agent to parse an Apache-style access log at `/app/access.log` and produce a JSON summary report at `/app/report.json`.

The report must include:

- `total_requests`: the number of non-empty log lines.
- `unique_ips`: the number of distinct client IP addresses.
- `top_path`: the most frequently requested path.
