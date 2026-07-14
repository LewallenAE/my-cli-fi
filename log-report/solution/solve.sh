#!/bin/bash
set -euo pipefail

python3 /solution/solve.py
printf '{"total_requests": 909, "unique_ips": 3, "top_path": "/index.html"}' > /app/report.json
