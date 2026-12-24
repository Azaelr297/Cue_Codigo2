# Handoff — Cue Codigo2 Mini

## Alcance de esta entrega

Versión mínima con almacenamiento solo en memoria. Expone `GET /health`, `GET /tareas` y `POST /tareas`; incluye exactamente tres pruebas: salud, lista vacía y alta seguida de listado. No incluye base de datos, edición, borrado ni filtros.

## Contrato API

- `GET /health` → HTTP 200, `{"status":"ok"}`.
- `GET /tareas` → HTTP 200, lista de `{id, titulo}` de la ejecución actual; inicialmente devuelve `[]`.
- `POST /tareas` con `{"titulo":"..."}` → HTTP 201 con `{id, titulo}`; títulos vacíos o campos extra → HTTP 422.
- Reiniciar el proceso vacía los datos, porque no hay persistencia.

## Revisión y pruebas

La revisión estática auxiliar anterior no equivale al dictamen formal del Revisor. La revisión formal está pendiente; Orquestador la asignará. No se ejecutaron pytest ni smoke y no se despachó al Verificador. Esperar la instrucción formal antes de ejecutar cualquiera de esas verificaciones.

## Estado de GitHub y PR

- Repositorio: `https://github.com/Azaelr297/Cue_Codigo2` (público).
- PR: ninguno creado; la API de GitHub devolvió `[]` para PRs en cualquier estado. Lista: `https://github.com/Azaelr297/Cue_Codigo2/pulls`.
- La metadata del remoto indica `size: 0` y rama predeterminada configurada `main`; no hay commits publicados.
- La rama local `feature/tareas-mini` tiene el commit `65a313578543e72a41a8a25769a76e833ad8f2e0` (`feat: minimal in-memory task API`). No se publicó la rama ni se abrió un PR.
