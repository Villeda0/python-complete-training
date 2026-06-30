# Laboratorio 01 - Entorno y herramientas

## Objetivo

Configurar un proyecto Python 3.12 con ambiente virtual, Poetry, pyproject.toml, black, isort, ruff, mypy, pytest y pre-commit.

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
- mypy.
- pytest.
- pre-commit.
- Git.

## Estado

Configuración realizada en equipo personal debido a falta de permisos de instalación en el equipo corporativo.

## Comandos ejecutados

```bash
python --version
pip --version
pip install poetry
poetry init
poetry config virtualenvs.in-project true
poetry add --group dev black isort ruff pre-commit mypy pytest
poetry add pydantic httpx
git init
poetry run pre-commit install
git add .
git commit -m "Inicializa proyecto de capacitacion Python"