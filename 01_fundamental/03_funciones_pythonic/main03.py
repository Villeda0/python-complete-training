import random
import time
from collections.abc import Callable, Generator
from contextlib import contextmanager
from functools import wraps
from typing import Any, TypeVar

T = TypeVar("T")


def retry(max_attempts: int = 3, backoff: float = 1.0) -> Callable[..., Any]:
    def decorator(func: Callable[..., T]) -> Callable[..., T]:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> T:
            last_error: Exception | None = None

            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as error:
                    last_error = error
                    print(f"Intento {attempt} fallido: {error}")
                    time.sleep(backoff * attempt)

            raise RuntimeError("Se agotaron los reintentos") from last_error

        return wrapper

    return decorator


def batch_generator(items: list[T], batch_size: int) -> Generator[list[T], None, None]:
    for index in range(0, len(items), batch_size):
        yield items[index : index + batch_size]


@contextmanager
def timer(name: str) -> Generator[None, None, None]:
    start = time.perf_counter()
    try:
        yield
    finally:
        end = time.perf_counter()
        print(f"{name} terminó en {end - start:.4f} segundos")


@retry(max_attempts=3, backoff=0.5)
def unstable_process() -> str:
    if random.choice([True, False]):
        raise ValueError("Error temporal simulado")
    return "Proceso exitoso"


def main() -> None:
    numbers = list(range(1, 21))

    with timer("Procesamiento por lotes"):
        for batch in batch_generator(numbers, 5):
            print(batch)

    result = unstable_process()
    print(result)


if __name__ == "__main__":
    main()
