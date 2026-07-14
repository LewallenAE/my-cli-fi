Analyze the Apache-style access log at /app/access.log and produce the requested traffic summary.

1. Write /app/report.json as a valid JSON object containing exactly the keys total_requests, unique_ips, and top_path.
2. Set total_requests to the number of nonempty log entries.
3. Set unique_ips to the number of distinct client IP addresses in the first whitespace-delimited field.
4. Set top_path to the request path that occurs most often.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.