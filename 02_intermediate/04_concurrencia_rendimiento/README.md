# Laboratorio 04 - Concurrencia y rendimiento

## Objetivo

Comparar diferentes formas de ejecutar tareas de entrada/salida en Python:

- Ejecución secuencial.
- Ejecución con hilos.
- Ejecución asíncrona con `asyncio`.

El laboratorio consume varias URLs de prueba y mide el tiempo aproximado de cada estrategia.

## Conceptos aplicados

- `time.perf_counter`
- `ThreadPoolExecutor`
- `asyncio`
- `async` y `await`
- `httpx.Client`
- `httpx.AsyncClient`
- `asyncio.gather`
- pruebas con `pytest`
- `monkeypatch`

## Archivos

- `concurrency_demo.py`: funciones de concurrencia y ejecución principal.
- `tests/test_concurrency_demo.py`: pruebas unitarias sin depender de internet.

## Ejecutar script

Desde la raíz del proyecto:

```bash
poetry run python 02_intermediate/04_concurrencia_rendimiento/concurrency_demo.py
```

## Ejecutar pruebas

```bash
poetry run pytest 02_intermediate/04_concurrencia_rendimiento/tests
```

## Ejecutar validaciones

```bash
poetry run black .
poetry run isort .
poetry run ruff check .
poetry run mypy .
poetry run pre-commit run --all-files
```

## Resultado esperado

El modo secuencial normalmente será más lento, mientras que hilos y ejecución asíncrona pueden ser más rápidos para tareas de entrada/salida como peticiones HTTP.

Este laboratorio demuestra cómo mejorar el rendimiento cuando el programa pasa mucho tiempo esperando respuestas externas.