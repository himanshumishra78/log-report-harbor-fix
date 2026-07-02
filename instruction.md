There is an Apache-style access log at `/app/access.log`. Parse it and write a
JSON summary report to `/app/report.json`.

The report must be a single JSON object with exactly these keys: `total_requests`,
`unique_ips`, `top_path`.

Success criteria:

1. `/app/report.json` exists and contains a single valid JSON object.
2. `total_requests` is an integer equal to the number of request lines in
   `/app/access.log`.
3. `unique_ips` is an integer equal to the number of distinct client IP
   addresses in `/app/access.log`.
4. `top_path` is a string equal to the request path (e.g. `/index.html`)
   that appears most often across all requests in `/app/access.log`.
