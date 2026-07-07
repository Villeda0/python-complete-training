# Laboratorio 08 - Arquitectura Hexagonal

## Objetivo

Aplicar arquitectura hexagonal en un caso sencillo de creación de órdenes.

El laboratorio separa el dominio, los casos de uso, los puertos y los adaptadores para evitar que la lógica de negocio dependa directamente de frameworks, bases de datos o servicios externos.

## Estructura

```text
domain/
application/
ports/
adapters/
tests/
```

## Capas

## Domain

Contiene las entidades y reglas de negocio principales.

Ejemplo:

- `Order`
- `OrderItem`

## Application

Contiene los casos de uso del sistema.

Ejemplo:

- `CreateOrderUseCase`

## Ports

Define contratos o interfaces que la aplicación necesita.

Ejemplo:

- `OrderRepository`
- `NotificationService`

## Adapters

Implementa los contratos definidos en los puertos.

Ejemplo:

- `InMemoryOrderRepository`
- `ConsoleNotificationService`

## Ejecutar script

```bash
poetry run python 02_intermediate/08_arquitectura_hexagonal/main_hexagonal.py
```

## Ejecutar pruebas

```bash
poetry run pytest 02_intermediate/08_arquitectura_hexagonal/tests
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

El laboratorio debe crear una orden, calcular su total, guardarla mediante un repositorio y enviar una notificación usando abstracciones.

Este diseño permite cambiar los adaptadores sin modificar la lógica principal.