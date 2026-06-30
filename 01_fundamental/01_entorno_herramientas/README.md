# Laboratorio 01 - Entorno y herramientas

## Objetivo

Configurar un proyecto Python 3.12 con ambiente virtual, Poetry, pyproject.toml, black, isort, ruff y pre-commit.

## Contenidos trabajados

- Python 3.12.
- Ambientes virtuales.
- Poetry.
- VS Code.
- pyproject.toml.
- PEP 8.
- PEP 20.
- black.
- isort.
- ruff.
- pre-commit.

## Estado

Completado
## Comandos preparados

```bash
python --version
pip --version
pip install poetry
poetry new orders-training
cd orders-training
poetry add --group dev black isort ruff pre-commit mypy pytest
poetry run pre-commit install