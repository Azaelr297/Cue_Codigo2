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

## F4 — Pruebas acordadas
- Tres pruebas cubren salud, lista vacía y alta seguida de listado.
- El Verificador ejecutará pytest y smoke solo después de la aprobación estática del Revisor.

## Fuera de alcance
- Base de datos o persistencia tras reinicio, edición, eliminación, filtros, estados, usuarios y autenticación.
