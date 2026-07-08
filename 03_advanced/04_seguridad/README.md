# Laboratorio 04 - Seguridad

## Objetivo

Aplicar conceptos básicos de seguridad en Python.

El laboratorio implementa hash de contraseñas, verificación segura, generación y validación de tokens JWT, expiración de tokens y validación básica de permisos.

## Conceptos aplicados

- Hash de contraseñas
- passlib
- bcrypt
- JWT
- python-jose
- expiración de tokens
- validación de permisos
- manejo de errores
- pruebas unitarias

## Archivos

- `security_tools.py`: funciones de seguridad.
- `tests/test_security_tools.py`: pruebas unitarias.

## Ejecutar pruebas

```bash
poetry run pytest 03_advanced/04_seguridad/tests
```

## Ejecutar validaciones

```bash
poetry run black .
poetry run isort .
poetry run ruff check .
poetry run mypy .
poetry run pytest
poetry run pre-commit run --all-files
```

## Resultado esperado

Todas las pruebas deben pasar correctamente.

Este laboratorio demuestra prácticas básicas para proteger credenciales, validar identidad mediante tokens y controlar permisos de usuario.