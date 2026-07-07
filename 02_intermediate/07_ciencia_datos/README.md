# Laboratorio 07 - Ciencia de datos

## Objetivo

Realizar un análisis básico de datos usando `pandas`.

El laboratorio carga datos desde CSV, valida columnas, calcula totales, filtra ventas pagadas y genera métricas agrupadas.

## Conceptos aplicados

- pandas
- DataFrame
- lectura de CSV
- validación de columnas
- columnas calculadas
- filtros
- groupby
- sort_values
- pruebas unitarias

## Archivos

- `data/sales.csv`: datos de ejemplo.
- `data_analysis.py`: funciones de análisis.
- `tests/test_data_analysis.py`: pruebas unitarias.

## Ejecutar script

```bash
poetry run python 02_intermediate/07_ciencia_datos/data_analysis.py
```

## Ejecutar pruebas

```bash
poetry run pytest 02_intermediate/07_ciencia_datos/tests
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

El script debe imprimir el total vendido, ventas por categoría y principales clientes.