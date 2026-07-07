# Laboratorio 03 - Pruebas y TDD

## Objetivo

Practicar pruebas unitarias con pytest aplicando principios básicos de TDD.

El laboratorio incluye funciones simples de cálculo y validación de totales de órdenes. Las pruebas cubren casos correctos, casos de error, parametrización y validación de excepciones.

## Conceptos aplicados

- pytest
- pruebas unitarias
- TDD
- assert
- pytest.raises
- pytest.mark.parametrize
- Decimal para cálculos precisos
- validaciones de negocio

## Archivos

- `calculator.py`: funciones a probar.
- `tests/test_calculator.py`: pruebas unitarias del laboratorio.

## Ejecutar pruebas

Desde la raíz del proyecto:

```bash
poetry run pytest 02_intermediate/03_pruebas_tdd/tests