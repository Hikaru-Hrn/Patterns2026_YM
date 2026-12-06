#!/usr/bin/env bash
set -euo pipefail

BASE_URL="${1:-http://127.0.0.1:8000}"
NOMENCLATURE_CODE="${2:?Укажите unique_code номенклатуры вторым аргументом}"

curl --fail-with-body --silent --show-error \
  --request DELETE \
  "$BASE_URL/api/entities/nomenclature/$NOMENCLATURE_CODE" | python3 -m json.tool --no-ensure-ascii
