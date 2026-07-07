import asyncio
import time
from concurrent.futures import ThreadPoolExecutor
from typing import Callable, TypeVar

import httpx

T = TypeVar("T")

URLS = [
    "https://jsonplaceholder.typicode.com/posts/1",
    "https://jsonplaceholder.typicode.com/posts/2",
    "https://jsonplaceholder.typicode.com/posts/3",
    "https://jsonplaceholder.typicode.com/posts/4",
    "https://jsonplaceholder.typicode.com/posts/5",
]


def measure_time(function: Callable[[], T]) -> tuple[T, float]:
    start_time = time.perf_counter()

    result = function()

    elapsed_time = time.perf_counter() - start_time

    return result, elapsed_time


def fetch_url(url: str) -> dict[str, object]:
    with httpx.Client(timeout=10.0) as client:
        response = client.get(url)
        response.raise_for_status()

        data = response.json()

        if not isinstance(data, dict):
            raise ValueError("La respuesta no tiene formato de objeto JSON")

        return data


def fetch_sequential(urls: list[str]) -> list[dict[str, object]]:
    results = []

    for url in urls:
        results.append(fetch_url(url))

    return results


def fetch_with_threads(urls: list[str]) -> list[dict[str, object]]:
    with ThreadPoolExecutor(max_workers=5) as executor:
        results = list(executor.map(fetch_url, urls))

    return results


async def fetch_url_async(
    client: httpx.AsyncClient,
    url: str,
) -> dict[str, object]:
    response = await client.get(url)
    response.raise_for_status()

    data = response.json()

    if not isinstance(data, dict):
        raise ValueError("La respuesta no tiene formato de objeto JSON")

    return data


async def fetch_async(urls: list[str]) -> list[dict[str, object]]:
    async with httpx.AsyncClient(timeout=10.0) as client:
        tasks = [fetch_url_async(client, url) for url in urls]

        return await asyncio.gather(*tasks)


def main() -> None:
    sequential_results, sequential_time = measure_time(lambda: fetch_sequential(URLS))

    thread_results, thread_time = measure_time(lambda: fetch_with_threads(URLS))

    async_results, async_time = measure_time(lambda: asyncio.run(fetch_async(URLS)))

    print("Resultados obtenidos:")
    print(f"Secuencial: {len(sequential_results)} respuestas en {sequential_time:.2f}s")
    print(f"Hilos: {len(thread_results)} respuestas en {thread_time:.2f}s")
    print(f"Asíncrono: {len(async_results)} respuestas en {async_time:.2f}s")


if __name__ == "__main__":
    main()
