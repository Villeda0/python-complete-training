# Laboratorio 06 - Patrones de diseño

## Objetivo

Aplicar patrones de diseño comunes en Python usando un caso sencillo de checkout de órdenes.

El laboratorio implementa creación de pagos, cálculo de envío y persistencia desacoplada.

## Patrones aplicados

## Factory

`PaymentProcessorFactory` crea el procesador correcto según el método de pago:

- `CardPaymentProcessor`
- `CashPaymentProcessor`
- `TransferPaymentProcessor`

Esto evita tener lógica condicional repetida en todo el sistema.

## Strategy

`ShippingStrategy` permite cambiar la forma de calcular el costo de envío sin modificar `CheckoutService`.

Estrategias disponibles:

- `StandardShipping`
- `ExpressShipping`
- `PickupShipping`

## Repository

`OrderRepository` separa la lógica de negocio de la forma en que se guardan las órdenes.

En este laboratorio se usa:

- `InMemoryOrderRepository`

En un sistema real podría cambiarse por una base de datos sin afectar el servicio principal.

## Archivos

- `design_patterns.py`: implementación del laboratorio.
- `tests/test_design_patterns.py`: pruebas unitarias.

## Ejecutar pruebas

```bash
poetry run pytest 02_intermediate/06_patrones_diseno/tests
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

Este laboratorio demuestra cómo los patrones de diseño ayudan a crear código más organizado, extensible y fácil de mantener.