import time
from pathlib import Path
from typing import Any

import httpx

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_PATH = BASE_DIR / "downloaded_post.json"

API_URL = "https://jsonplaceholder.typicode.com/posts/1"


def get_with_retries(
    url: str,
    max_attempts: int = 3,
    backoff: float = 1.0,
    timeout: float = 5.0,
) -> dict[str, Any]:
    last_error: Exception | None = None

    for attempt in range(1, max_attempts + 1):
        try:
            with httpx.Client(timeout=timeout) as client:
                response = client.get(url)
                response.raise_for_status()

                data = response.json()

                if not isinstance(data, dict):
                    raise ValueError("La respuesta JSON debe ser un objeto.")

                return data

        except httpx.HTTPStatusError as error:
            last_error = error
            print(f"Error HTTP en intento {attempt}: {error}")

        except httpx.TimeoutException as error:
            last_error = error
            print(f"Timeout en intento {attempt}: {error}")

        except httpx.RequestError as error:
            last_error = error
            print(f"Error de red en intento {attempt}: {error}")

        except ValueError as error:
            last_error = error
            print(f"Error de validación en intento {attempt}: {error}")

        time.sleep(backoff * attempt)

    raise RuntimeError("No se pudo completar la petición HTTP.") from last_error


def download_stream(url: str, output_path: Path, timeout: float = 10.0) -> None:
    with httpx.Client(timeout=timeout) as client:
        with client.stream("GET", url) as response:
            response.raise_for_status()

            with output_path.open("wb") as file:
                for chunk in response.iter_bytes():
                    file.write(chunk)


def main() -> None:
    print("Consultando API...")
    data = get_with_retries(API_URL)

    print("Respuesta obtenida:")
    print(data)

    print("\nDescargando respuesta por streaming...")
    download_stream(API_URL, OUTPUT_PATH)

    print(f"Archivo descargado en: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
