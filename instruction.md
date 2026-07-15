There is an Apache style access log at /app/access.log. Analyze it and write the result as valid JSON to /app/report.json.

The JSON object must satisfy these success criteria:

1. `total_requests` is the total number of non-empty requests in the access log.
2. `unique_ips` is the number of distinct client IP addresses in the access log.
3. `top_path` is the request path that appears most frequently in the access log.