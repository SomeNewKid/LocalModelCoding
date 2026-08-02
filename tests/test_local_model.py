"""Tests for direct Ollama model calls."""

from __future__ import annotations

from typing import Any

from local_model_coding.config import OLLAMA_NUM_CTX, OLLAMA_NUM_PREDICT
from local_model_coding.local_model import LocalModelRunner


class FakeOllamaClient:
    """Fake Ollama client that records generate calls."""

    def __init__(self) -> None:
        """Create an empty fake client."""
        self.calls: list[dict[str, Any]] = []

    def generate(
        self,
        model: str,
        prompt: str,
        *,
        stream: bool = False,
        keep_alive: str | int | None = None,
        options: dict[str, Any] | None = None,
    ) -> dict[str, str]:
        """Record a generate call and return a fake response."""
        self.calls.append(
            {
                "model": model,
                "prompt": prompt,
                "stream": stream,
                "keep_alive": keep_alive,
                "options": options,
            }
        )
        return {"response": "fake response"}


def test_generate_uses_twenty_minute_keep_alive() -> None:
    """Verify local model calls keep the Ollama model loaded temporarily."""
    client = FakeOllamaClient()
    runner = LocalModelRunner(client)

    response = runner.generate("example-model", "prompt")

    assert response == "fake response"
    assert client.calls == [
        {
            "model": "example-model",
            "prompt": "prompt",
            "stream": False,
            "keep_alive": "20m",
            "options": {
                "num_ctx": OLLAMA_NUM_CTX,
                "num_predict": OLLAMA_NUM_PREDICT,
            },
        }
    ]


def test_unload_explicitly_unloads_model() -> None:
    """Verify unload sends the Ollama unload request."""
    client = FakeOllamaClient()
    runner = LocalModelRunner(client)

    runner.unload("example-model")

    assert client.calls == [
        {
            "model": "example-model",
            "prompt": "",
            "stream": False,
            "keep_alive": 0,
            "options": {"num_predict": 0},
        }
    ]
