# Cue Codigo2 Mini

Una API pequeña para guardar y consultar tareas durante la ejecución del programa. Mantiene el alcance mínimo: **agregar y listar** tareas, sin base de datos ni cuentas.

Los datos se guardan en memoria y se reinician al detener o reiniciar la aplicación. La API expone solo `/health`, `GET /tareas` y `POST /tareas`; las rutas automáticas de documentación y OpenAPI están desactivadas.

## Instalar y ejecutar

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
pytest -q
uvicorn app.main:app --reload
```

## Prueba rápida en vivo

Con la API corriendo localmente, desde otra terminal ejecuta `./scripts/smoke.sh`. El smoke verifica salud, alta HTTP 201 y que la tarea nueva aparezca en el listado. Como el almacenamiento es temporal y en memoria, reiniciar el servidor elimina esos datos.

## Integración continua

`.github/workflows/ci.yml` instala `requirements.txt` y ejecuta `python -m compileall -q app` y `python -m pytest -q` en pull requests dirigidos a `main`, incluidos los PR en borrador, y en cambios a `main`. El smoke no forma parte del CI.

## API

- `GET /health` confirma que la API está activa.
- `GET /tareas` devuelve la lista actual; al iniciar, responde `[]`.
- `POST /tareas` acepta `{"titulo":"Revisar lote"}` y devuelve HTTP 201 con el `id` y título. Recorta espacios y rechaza títulos vacíos o campos extra con HTTP 422.

No incluye edición, borrado, filtros, estados de tarea, persistencia ni autenticación.
