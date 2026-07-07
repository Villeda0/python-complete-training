import asyncio
import sys
from pathlib import Path

import pytest

MODULE_PATH = Path(__file__).resolve().parents[1]
sys.path.append(str(MODULE_PATH))

from concurrency_demo import (  # noqa: E402
    fetch_async,
    fetch_sequential,
    fetch_with_threads,
    measure_time,
)


def test_measure_time() -> None:
    result, elapsed_time = measure_time(lambda: "ok")

    assert result == "ok"
    assert elapsed_time >= 0


def test_fetch_sequential(monkeypatch: pytest.MonkeyPatch) -> None:
    def fake_fetch_url(url: str) -> dict[str, object]:
        return {"url": url, "status": "ok"}

    monkeypatch.setattr("concurrency_demo.fetch_url", fake_fetch_url)

    results = fetch_sequential(["url-1", "url-2"])

    assert len(results) == 2
    assert results[0]["url"] == "url-1"
    assert results[1]["url"] == "url-2"


def test_fetch_with_threads(monkeypatch: pytest.MonkeyPatch) -> None:
    def fake_fetch_url(url: str) -> dict[str, object]:
        return {"url": url, "status": "ok"}

    monkeypatch.setattr("concurrency_demo.fetch_url", fake_fetch_url)

    results = fetch_with_threads(["url-1", "url-2"])

    assert len(results) == 2
    assert results[0]["status"] == "ok"


def test_fetch_async(monkeypatch: pytest.MonkeyPatch) -> None:
    async def fake_fetch_url_async(
        client: object,
        url: str,
    ) -> dict[str, object]:
        return {"url": url, "status": "ok"}

    monkeypatch.setattr("concurrency_demo.fetch_url_async", fake_fetch_url_async)

    results = asyncio.run(fetch_async(["url-1", "url-2"]))

    assert len(results) == 2
    assert results[0]["url"] == "url-1"
    assert results[1]["url"] == "url-2"
