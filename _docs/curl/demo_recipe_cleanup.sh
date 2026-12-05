#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
BASE_URL="${1:-http://127.0.0.1:8000}"
NOMENCLATURE_NAME="${2:-Сливочное масло}"

printf '=== 1. Рецепты до удаления ===\n'
"$SCRIPT_DIR/get_recipes.sh" "$BASE_URL"

NOMENCLATURE_CODE="$(
  curl --fail-with-body --silent --show-error \
    "$BASE_URL/api/entities/nomenclature" |
    NOMENCLATURE_NAME="$NOMENCLATURE_NAME" python3 -c '
import json
import os
import sys

items = json.load(sys.stdin)
name = os.environ["NOMENCLATURE_NAME"]
item = next((item for item in items if item.get("name") == name), None)
if item is None:
    raise SystemExit(f"Номенклатура не найдена: {name}")
print(item["unique_code"])
'
)"

printf '\n=== 2. Удаление номенклатуры %s (%s) ===\n' \
  "$NOMENCLATURE_NAME" "$NOMENCLATURE_CODE"
"$SCRIPT_DIR/delete_nomenclature.sh" "$BASE_URL" "$NOMENCLATURE_CODE"

printf '\n=== 3. Рецепты после удаления ===\n'
"$SCRIPT_DIR/get_recipes.sh" "$BASE_URL"

printf '\n=== 4. Записи журнала об удалении и очистке ===\n'
curl --fail-with-body --silent --show-error \
  "$BASE_URL/api/log/report/TXT" |
  grep -E 'operation: delete_entity|remove_nomenclature_from_recipe'
