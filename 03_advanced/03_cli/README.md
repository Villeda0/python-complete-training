# Laboratorio 03 - CLI

## Objetivo

Crear una interfaz de línea de comandos para administrar órdenes usando `argparse`.

El laboratorio permite crear, listar y consultar órdenes desde terminal, guardando la información en un archivo JSON local.

## Conceptos aplicados

- CLI
- argparse
- subcomandos
- argumentos requeridos
- lectura y escritura JSON
- pathlib
- manejo de errores
- pruebas unitarias

## Comandos disponibles

Crear una orden:

```bash
poetry run python 03_advanced/03_cli/orders_cli.py create --customer Rodrigo --total 1200
```

Listar órdenes:

```bash
poetry run python 03_advanced/03_cli/orders_cli.py list
```

Consultar una orden:

```bash
poetry run python 03_advanced/03_cli/orders_cli.py get --id 1
```

## Ejecutar pruebas

```bash
poetry run pytest 03_advanced/03_cli/tests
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

La CLI debe permitir crear órdenes, almacenarlas en JSON, listarlas y consultarlas por ID.