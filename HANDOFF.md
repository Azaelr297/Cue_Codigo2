# Handoff — Cue Codigo2 Mini

## Alcance aprobado

Implementación mínima en memoria: `GET /health`, `GET /tareas` y `POST /tareas`. Las pruebas son exactamente tres: estado saludable, listado inicialmente vacío y alta seguida de listado. No hay base de datos, edición, borrado ni filtros.

## Contrato API

- `GET /health` → HTTP 200, `{"status":"ok"}`.
- `GET /tareas` → HTTP 200, lista de `{id, titulo}` para la ejecución actual.
- `POST /tareas` con `{"titulo":"..."}` → HTTP 201; título vacío o campo desconocido → HTTP 422.
- El almacenamiento solo dura mientras corre el proceso; reiniciar borra los datos.

## Revisión y verificación

El Revisor dio aprobación estática al alcance y archivos staged en la rama local `feature/tareas-mini`. La suite pytest y el smoke no fueron ejecutados durante la implementación ni la revisión. Verificador puede ejecutarlos ahora, tras esta aprobación, y guardar evidencia bajo `/workspace/verificacion/`.

## Estado del remoto

El remoto `Azaelr297/Cue_Codigo2` se encontró vacío, sin commits ni rama `main`. La rama local `feature/tareas-mini` no puede derivarse de `main` hasta que exista esa rama remota. No se publicó ni se abrió PR.
