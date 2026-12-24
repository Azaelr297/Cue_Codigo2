# Handoff — Cue Codigo2 Mini

## Alcance de esta entrega

Versión mínima con almacenamiento solo en memoria. Expone `GET /health`, `GET /tareas` y `POST /tareas`; incluye exactamente tres pruebas: salud, lista vacía y alta seguida de listado. No se modificó código funcional.

## Contrato API

- `GET /health` → HTTP 200, `{"status":"ok"}`.
- `GET /tareas` → HTTP 200, lista de `{id, titulo}` de la ejecución actual; inicialmente devuelve `[]`.
- `POST /tareas` con `{"titulo":"..."}` → HTTP 201 con `{id, titulo}`; títulos vacíos o campos extra → HTTP 422.
- Reiniciar el proceso vacía los datos, porque no hay persistencia.

## Diagnóstico y corrección de CI

Antes de este cambio, GitHub reportaba `total_count: 0` workflows, ninguna ejecución para `feature/tareas-mini` y ningún check en el PR #1; tampoco había archivos locales en `.github/workflows/`. La causa fue la ausencia de configuración de Actions, no un fallo de pytest.

Se añadió `.github/workflows/ci.yml` en esta rama. Configura `pull_request` dirigido a `main` (incluidos PR en borrador) y `push` a `main`; instala `requirements.txt`, ejecuta `python -m compileall -q app` y la suite con `python -m pytest -q` en Python 3.12. Smoke no forma parte del workflow.

## Revisión y verificación

La revisión estática formal del Revisor sigue pendiente; Orquestador la asignará al nuevo diff. El Verificador reportó previamente pytest 3/3 y smoke base/ampliado pasados. En este cambio no se ejecutaron pytest ni smoke localmente y el Verificador no fue despachado. Actions se disparó para el PR draft, pero el job terminó en `failure` antes de iniciar pasos; pytest no se ejecutó. El check no constituye un resultado de la suite. No fusionar.

## Estado de GitHub

- Repositorio público: `https://github.com/Azaelr297/Cue_Codigo2`.
- `main` contiene el README mínimo aprobado en `30c7764507490661ea3c9d88cda6c5271d070561`.
- PR **#1 — OPEN, DRAFT, no fusionado**, base `main`, head `feature/tareas-mini`: https://github.com/Azaelr297/Cue_Codigo2/pull/1.

## Fuentes

- GitHub Actions API de workflows: https://api.github.com/repos/Azaelr297/Cue_Codigo2/actions/workflows
- GitHub Actions API de ejecuciones: https://api.github.com/repos/Azaelr297/Cue_Codigo2/actions/runs
- Guía oficial de diagnóstico de triggers: https://docs.github.com/en/actions/how-tos/troubleshoot-workflows
- Eventos oficiales que disparan workflows: https://docs.github.com/en/actions/using-workflows/events-that-trigger-workflows
