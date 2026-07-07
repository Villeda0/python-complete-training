# Laboratorio 09 - APIs web con FastAPI

## Objetivo

Construir una API REST con FastAPI para gestionar órdenes, incluyendo validación con Pydantic, autenticación JWT básica, CORS, documentación OpenAPI y pruebas de integración.

## Contenidos aplicados

- FastAPI.
- Routers/endpoints.
- Dependencias.
- Pydantic.
- SQLAlchemy.
- SQLite.
- JWT.
- OAuth2PasswordBearer.
- CORS.
- OpenAPI/Swagger.
- Tests de integración.

## Endpoints implementados

### Health check

## http
GET /
### Usuarios
POST /users
### Login
POST /login
### Orders
POST /orders
GET /orders
GET /orders/{order_id}
PATCH /orders/{order_id}
DELETE /orders/{order_id}