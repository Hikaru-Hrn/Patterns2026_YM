#!/usr/bin/env bash
set -euo pipefail

BASE_URL="${1:-http://127.0.0.1:8000}"

curl --fail-with-body --silent --show-error \
  "$BASE_URL/api/entities/receipt" | python3 -m json.tool --no-ensure-ascii
