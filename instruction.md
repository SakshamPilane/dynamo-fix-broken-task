A web-server access log in Apache/NGINX combined format is at /app/access.log. Parse it and
write a JSON summary to /app/report.json. Do not modify /app/access.log.

/app/report.json must be a single JSON object with exactly these three keys:

- "total_requests" (integer): the number of request lines in the log. Ignore blank lines.
- "unique_ips" (integer): the count of distinct client IP addresses, where the client IP is
  the first whitespace-separated field of each request line.
- "top_path" (string): the request path (the path portion of the quoted HTTP request line,
  e.g. "/index.html") that appears in the most request lines. If two or more paths are tied
  for the most requests, use the lexicographically smallest of the tied paths.

Success criteria:
1. /app/report.json exists and parses as a single JSON object.
2. "total_requests" equals the number of request lines in /app/access.log.
3. "unique_ips" equals the number of distinct client IP addresses in the log.
4. "top_path" is the most-requested path (ties broken lexicographically).

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
