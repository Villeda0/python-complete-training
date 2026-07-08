# Proyecto Final - Orders API

## Objetivo

Desarrollar una API final de órdenes integrando los principales temas de la capacitación Python.

El proyecto implementa usuarios, autenticación JWT, creación de órdenes, consulta de órdenes, pago de órdenes y eliminación de órdenes.

## Tecnologías aplicadas

- Python 3.12
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- JWT
- passlib
- bcrypt
- pytest
- black
- isort
- ruff
- mypy
- pre-commit

## Estructura

```text
app/
├── api/
│   ├── routes.py
│   └── schemas.py
├── application/
│   └── order_service.py
├── domain/
│   └── entities.py
├── infrastructure/
│   ├── database.py
│   └── models.py
├── security/
│   └── auth.py
└── main.py

tests/
└── test_final_orders.py
```

## Funcionalidades

- Registro de usuarios.
- Login con JWT.
- Protección de endpoints con Bearer token.
- Crear órdenes.
- Listar órdenes del usuario autenticado.
- Consultar orden por ID.
- Marcar orden como pagada.
- Eliminar orden.
- Pruebas automatizadas.

## Ejecutar API

Desde la raíz del proyecto:

```bash
poetry run uvicorn app.main:app --reload --app-dir 03_advanced/proyecto_final_orders
```

Swagger:

```text
http://127.0.0.1:8000/docs
```

## Flujo de prueba manual

1. Crear usuario en `POST /users`.
2. Iniciar sesión en `POST /login`.
3. Autorizar Swagger con usuario y contraseña.
4. Crear orden en `POST /orders`.
5. Listar órdenes en `GET /orders`.
6. Pagar orden en `PATCH /orders/{order_id}/pay`.
7. Eliminar orden en `DELETE /orders/{order_id}`.

## Ejecutar pruebas

```bash
poetry run pytest 03_advanced/proyecto_final_orders/tests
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

Todas las pruebas y validaciones deben pasar correctamente.

Este proyecto final integra fundamentos del lenguaje, acceso a datos, APIs, seguridad, pruebas, arquitectura por capas y herramientas de calidad.