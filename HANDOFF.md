# Handoff — Cue Codigo2 Mini

## Alcance de esta entrega

Versión mínima con almacenamiento solo en memoria. Expone `GET /health`, `GET /tareas` y `POST /tareas`; incluye exactamente tres pruebas: salud, lista vacía y alta seguida de listado. No incluye base de datos, edición, borrado ni filtros.

## Contrato API

- `GET /health` → HTTP 200, `{"status":"ok"}`.
- `GET /tareas` → HTTP 200, lista de `{id, titulo}` de la ejecución actual; inicialmente devuelve `[]`.
- `POST /tareas` con `{"titulo":"..."}` → HTTP 201 con `{id, titulo}`; títulos vacíos o campos extra → HTTP 422.
- Reiniciar el proceso vacía los datos, porque no hay persistencia.

## Revisión y verificación

La revisión estática formal del Revisor está pendiente; Orquestador la asignará. La revisión auxiliar anterior no es una aprobación formal. Pytest y smoke siguen suspendidos, no se han ejecutado y el Verificador no ha sido despachado. No fusionar.

## Estado de GitHub

- Repositorio público: `https://github.com/Azaelr297/Cue_Codigo2`.
- `main` ahora contiene solo el README mínimo aprobado, en el commit `30c7764507490661ea3c9d88cda6c5271d070561`.
- La rama publicada `feature/tareas-mini` está sincronizada sobre ese commit; el código del MVP queda en la rama feature.
- PR **#1 — OPEN, DRAFT, no fusionado**; base `main`, head `feature/tareas-mini`: https://github.com/Azaelr297/Cue_Codigo2/pull/1.
- No se ha asignado Revisor desde este subtask; Orquestador asignará la revisión formal.
