# Avance final - Capacitación Python Complete

## Estado general

Capacitación completada satisfactoriamente.

El proyecto contiene laboratorios organizados por nivel:

```text
01_fundamental/
02_intermediate/
03_advanced/
```

Cada módulo fue desarrollado con código funcional, documentación en README, pruebas automatizadas cuando aplicaba, validaciones de calidad y commits en Git.

---

## Nivel Fundamental

Se completaron los laboratorios correspondientes a fundamentos de Python:

- Entorno y herramientas.
- Fundamentos del lenguaje.
- Funciones y programación pythonic.
- Objetos y modelos de datos.
- Tipado estático y calidad.
- Librería estándar y entrada/salida.
- HTTP y consumo de APIs.

### Temas aplicados

- Python 3.12.
- Poetry.
- Entornos virtuales.
- Git.
- PEP8.
- black.
- isort.
- ruff.
- mypy.
- pre-commit.
- JSON.
- CSV.
- pathlib.
- logging.
- manejo de excepciones.
- funciones.
- decoradores.
- generadores.
- context managers.
- dataclasses.
- Pydantic.
- httpx.

---

## Nivel Intermedio

Se completaron los módulos:

```text
02_intermediate/
├── 01_acceso_datos_orm
├── 02_fastapi
├── 03_pruebas_tdd
├── 04_concurrencia_rendimiento
├── 05_solid
├── 06_patrones_diseno
├── 07_ciencia_datos
└── 08_arquitectura_hexagonal
```

### Temas aplicados

- SQLAlchemy.
- SQLite.
- CRUD.
- relaciones entre modelos.
- FastAPI.
- Swagger/OpenAPI.
- JWT.
- endpoints protegidos.
- pytest.
- TDD.
- pruebas unitarias.
- pruebas de integración.
- asyncio.
- ThreadPoolExecutor.
- httpx síncrono y asíncrono.
- principios SOLID.
- patrones Factory, Strategy y Repository.
- pandas.
- DataFrame.
- arquitectura hexagonal.
- separación por capas.
- ports y adapters.

---

## Nivel Avanzado

Se completaron los módulos:

```text
03_advanced/
├── 01_arquitectura_limpia
├── 02_empaquetado_ci_cd
├── 03_cli
├── 04_seguridad
└── proyecto_final_orders
```

### Temas aplicados

- Clean Architecture.
- entidades.
- casos de uso.
- interfaces.
- infraestructura.
- presentación.
- GitHub Actions.
- CI/CD.
- CLI con argparse.
- lectura y escritura de JSON.
- hash de contraseñas.
- bcrypt.
- passlib.
- JWT.
- expiración de tokens.
- validación de permisos.
- proyecto final integrador.

---

## Proyecto final - Orders API

Se desarrolló una API final de órdenes ubicada en:

```text
03_advanced/proyecto_final_orders/
```

### Funcionalidades implementadas

- Registro de usuarios.
- Login con JWT.
- Protección de endpoints con Bearer token.
- Creación de órdenes.
- Listado de órdenes por usuario autenticado.
- Consulta de orden por ID.
- Pago de órdenes.
- Eliminación de órdenes.
- Persistencia con SQLite.
- Modelos con SQLAlchemy.
- Validación con Pydantic.
- Pruebas automatizadas.

### Estructura principal

```text
app/
├── api/
├── application/
├── domain/
├── infrastructure/
├── security/
└── main.py

tests/
└── test_final_orders.py
```

---

## Validaciones ejecutadas

Durante el desarrollo se ejecutaron las siguientes validaciones:

```bash
poetry run black .
poetry run isort .
poetry run ruff check .
poetry run mypy .
poetry run pytest
poetry run pre-commit run --all-files
```

Resultado final:

- Formato correcto con black.
- Imports ordenados con isort.
- Reglas de linting aprobadas con ruff.
- Tipado estático validado con mypy.
- Pruebas automatizadas aprobadas con pytest.
- Hooks de pre-commit ejecutados correctamente.

---

## Pruebas

Se agregaron pruebas en los módulos principales usando pytest.

Las pruebas cubren:

- CRUD con ORM.
- Endpoints FastAPI.
- Login y JWT.
- Casos positivos.
- Casos negativos.
- Validación de errores.
- Servicios de dominio.
- CLI.
- Seguridad.
- Proyecto final Orders API.

---

## CI/CD

Se agregó un workflow de GitHub Actions en:

```text
.github/workflows/python-quality.yml
```

El pipeline ejecuta:

- Instalación de dependencias.
- black.
- isort.
- ruff.
- mypy.
- pytest.

Esto permite validar automáticamente la calidad del proyecto al subir cambios al repositorio.

---

## Consideraciones del entorno

La capacitación inició con bloqueos relacionados con permisos en el equipo corporativo para instalar y configurar herramientas como Python 3.12, Poetry y utilidades de calidad.

Para no detener el avance, el desarrollo se realizó temporalmente en un equipo personal con el entorno requerido. El proyecto queda listo para replicarse posteriormente en el equipo corporativo cuando se cuente con los permisos necesarios.

---

## Estado final

El proyecto queda completo y validado.

Se cubrieron los niveles:

- Fundamental.
- Intermedio.
- Avanzado.
- Proyecto final integrador.

La entrega incluye código, documentación, pruebas, validaciones de calidad, control de versiones y configuración básica de CI/CD.