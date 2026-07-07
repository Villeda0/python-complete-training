# Laboratorio 05 - Principios SOLID

## Objetivo

Aplicar principios SOLID en un caso sencillo de procesamiento de órdenes.

El laboratorio separa la lógica de dominio, descuentos, persistencia y notificaciones para evitar código acoplado.

## Principios aplicados

## S - Single Responsibility Principle

Cada clase tiene una responsabilidad clara:

- `Order`: representa una orden.
- `OrderItem`: representa un producto dentro de la orden.
- `DiscountStrategy`: define cómo aplicar descuentos.
- `OrderRepository`: define cómo guardar órdenes.
- `NotificationService`: define cómo enviar notificaciones.
- `OrderService`: coordina el procesamiento de una orden.

## O - Open/Closed Principle

El sistema puede extenderse con nuevos descuentos sin modificar `OrderService`.

Ejemplo:

- `NoDiscount`
- `PercentageDiscount`

Podrían agregarse después:

- `FixedAmountDiscount`
- `CouponDiscount`

## L - Liskov Substitution Principle

Cualquier implementación de `DiscountStrategy`, `OrderRepository` o `NotificationService` puede sustituir a otra mientras respete el contrato definido.

## I - Interface Segregation Principle

Las abstracciones son pequeñas y enfocadas:

- `DiscountStrategy` solo aplica descuentos.
- `OrderRepository` solo guarda órdenes.
- `NotificationService` solo envía mensajes.

## D - Dependency Inversion Principle

`OrderService` no depende directamente de clases concretas, sino de abstracciones:

```python
OrderRepository
NotificationService
DiscountStrategy
```

Esto permite probar el servicio usando implementaciones falsas o en memoria.

## Archivos

- `solid_orders.py`: implementación del ejemplo.
- `tests/test_solid_orders.py`: pruebas unitarias.

## Ejecutar pruebas

```bash
poetry run pytest 02_intermediate/05_solid/tests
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

Este laboratorio demuestra cómo SOLID ayuda a crear código más mantenible, extensible y fácil de probar.