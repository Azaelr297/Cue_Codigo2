# Cue Codigo2 Mini — mapa de funcionalidades

## F1 — Estado de la API
- `GET /health` devuelve HTTP 200 y `{"status":"ok"}`.

## F2 — Listado en memoria
- `GET /tareas` devuelve las tareas creadas durante la ejecución actual.
- Al iniciar una instancia nueva, el listado está vacío.

## F3 — Alta en memoria
- `POST /tareas` acepta un objeto con `titulo` no vacío.
- Recorta espacios; los títulos vacíos o compuestos de espacios y los campos adicionales se rechazan con HTTP 422.
- Una tarea válida se agrega a la lista en memoria y devuelve HTTP 201 con `id` y `titulo`.

## F4 — Pruebas y verificación
- La suite contiene tres pruebas: salud, lista vacía y alta seguida de listado.
- GitHub Actions ejecuta pytest automáticamente para pull requests, incluidos los borradores.
- El Verificador no repetirá pytest ni ejecutará smoke hasta la aprobación estática formal; smoke no forma parte del workflow.

## F5 — Integración continua
- `.github/workflows/ci.yml` configura GitHub Actions para `pull_request` hacia `main` y `push` a `main`.
- Instala `requirements.txt`, ejecuta `python -m compileall -q app` y `python -m pytest -q` con Python 3.12.

## Fuera de alcance
- Base de datos o persistencia tras reinicio, edición, eliminación, filtros, estados, usuarios y autenticación.
