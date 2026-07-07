# Laboratorio 08 - Acceso a datos y ORM

## Objetivo

Modelar entidades y relaciones usando SQLAlchemy ORM, gestionar operaciones CRUD y ejecutar pruebas con SQLite.

## Contenidos aplicados

- SQLite.
- SQLAlchemy ORM.
- Modelos.
- Relaciones.
- Sesiones.
- CRUD.
- Pydantic.
- Validación de datos.
- Pruebas con SQLite en memoria.

## Modelos implementados

### User

Representa un usuario o cliente.

Campos:

- id
- name
- email

Relación:

- Un usuario puede tener muchas órdenes.

### Order

Representa una orden.

Campos:

- id
- status
- total
- user_id

Relación:

- Una orden pertenece a un usuario.
- Una orden puede tener muchos items.

### OrderItem

Representa un producto dentro de una orden.

Campos:

- id
- product_name
- quantity
- unit_price
- order_id

Relación:

- Un item pertenece a una orden.

## Operaciones CRUD implementadas

- Crear usuario.
- Consultar usuario por ID.
- Listar usuarios.
- Crear orden.
- Consultar orden por ID.
- Listar órdenes.
- Actualizar estado de orden.
- Eliminar orden.

## Ejecución

Desde la raíz del proyecto:

```bash
poetry run python 02_intermediate/01_acceso_datos_orm/main_orm.py