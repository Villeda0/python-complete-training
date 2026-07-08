# Laboratorio 01 - Arquitectura Limpia

## Objetivo

Aplicar los principios de Clean Architecture en un caso sencillo de órdenes.

El laboratorio separa entidades, casos de uso, interfaces, infraestructura y presentación para mantener la lógica de negocio independiente de frameworks, bases de datos o servicios externos.

## Estructura

```text
entities/
use_cases/
interfaces/
infrastructure/
presentation/
tests/
```

## Capas

### Entities

Contiene las reglas de negocio principales.

Ejemplo:

- `Order`
- `OrderItem`

### Use Cases

Contiene las acciones principales del sistema.

Ejemplo:

- `CreateOrderUseCase`
- `PayOrderUseCase`

### Interfaces

Define contratos que los casos de uso necesitan.

Ejemplo:

- `OrderRepository`
- `NotificationService`

### Infrastructure

Contiene implementaciones concretas de los contratos.

Ejemplo:

- `InMemoryOrderRepository`
- `ConsoleNotificationService`

### Presentation

Contiene el punto de entrada del laboratorio.

Ejemplo:

- `main_clean.py`

## Ejecutar script

```bash
poetry run python 03_advanced/01_arquitectura_limpia/presentation/main_clean.py
```

## Ejecutar pruebas

```bash
poetry run pytest 03_advanced/01_arquitectura_limpia/tests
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

Todas las pruebas deben pasar correctamente.

Este laboratorio demuestra cómo Clean Architecture ayuda a separar reglas de negocio, casos de uso, contratos e implementaciones.