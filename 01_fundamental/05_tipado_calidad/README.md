# Laboratorio 05 - Tipado estático y calidad

## Objetivo

Aplicar type hints, validación estática y herramientas de calidad al código de laboratorios previos.

## Contenidos aplicados

- Type hints.
- mypy.
- pyright.
- ruff.
- black.
- isort.
- pre-commit.
- PEP 8.
- PEP 20.

## Comandos ejecutados

Desde la raíz del proyecto:

```bash
poetry run black .
poetry run isort .
poetry run ruff check .
poetry run mypy .
poetry run pre-commit run --all-files