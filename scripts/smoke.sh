#!/usr/bin/env bash
set -euo pipefail

BASE_URL="${BASE_URL:-http://127.0.0.1:8000}"
TITLE="Prueba smoke $(date +%s)"
TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

health_status="$(curl -sS -o "$TMP_DIR/health.json" -w '%{http_code}' "$BASE_URL/health")"
[[ "$health_status" == "200" ]]
python - "$TMP_DIR/health.json" <<'PY'
import json, sys
with open(sys.argv[1], encoding="utf-8") as file:
    assert json.load(file) == {"status": "ok"}
PY

python - "$TITLE" > "$TMP_DIR/payload.json" <<'PY'
import json, sys
print(json.dumps({"titulo": sys.argv[1]}))
PY
create_status="$(curl -sS -o "$TMP_DIR/created.json" -w '%{http_code}' -X POST "$BASE_URL/tareas" -H 'Content-Type: application/json' --data-binary "@$TMP_DIR/payload.json")"
[[ "$create_status" == "201" ]]
python - "$TMP_DIR/created.json" "$TITLE" <<'PY'
import json, sys
with open(sys.argv[1], encoding="utf-8") as file:
    task = json.load(file)
assert task["id"] > 0
assert task["titulo"] == sys.argv[2]
PY

list_status="$(curl -sS -o "$TMP_DIR/tasks.json" -w '%{http_code}' "$BASE_URL/tareas")"
[[ "$list_status" == "200" ]]
python - "$TMP_DIR/tasks.json" "$TITLE" <<'PY'
import json, sys
with open(sys.argv[1], encoding="utf-8") as file:
    tasks = json.load(file)
assert any(task["titulo"] == sys.argv[2] for task in tasks)
PY

printf 'Smoke OK: salud, alta HTTP 201 y listado en %s\n' "$BASE_URL"
