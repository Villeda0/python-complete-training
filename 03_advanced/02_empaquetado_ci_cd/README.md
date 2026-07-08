# Laboratorio 02 - Empaquetado y CI/CD

## Objetivo

Configurar un flujo básico de integración continua para validar automáticamente la calidad del proyecto Python.

Este laboratorio agrega un workflow de GitHub Actions que ejecuta herramientas de calidad y pruebas cada vez que se hace push o pull request.

## Conceptos aplicados

- Poetry
- pyproject.toml
- GitHub Actions
- CI/CD
- black
- isort
- ruff
- mypy
- pytest
- automatización de validaciones

## Archivo principal

El workflow se encuentra en:

```text
.github/workflows/python-quality.yml
```

## Flujo configurado

El pipeline realiza los siguientes pasos:

1. Descarga el repositorio.
2. Configura Python 3.12.
3. Instala Poetry.
4. Instala dependencias.
5. Ejecuta Black.
6. Ejecuta isort.
7. Ejecuta Ruff.
8. Ejecuta mypy.
9. Ejecuta pytest.

## Comandos equivalentes en local

```bash
poetry run black --check .
poetry run isort --check-only .
poetry run ruff check .
poetry run mypy .
poetry run pytest
```

## Importancia

Este flujo ayuda a detectar errores antes de integrar cambios al proyecto principal.

También permite asegurar que el código cumple estándares de formato, orden de imports, análisis estático y pruebas automatizadas.

## Resultado esperado

El workflow debe quedar listo para ejecutarse automáticamente en GitHub Actions cuando el repositorio se suba a GitHub.