"""Direct Ollama calls for local coding models."""

from __future__ import annotations

from typing import Any, Protocol

import ollama

from .config import OLLAMA_KEEP_ALIVE, OLLAMA_NUM_CTX, OLLAMA_NUM_PREDICT


class OllamaClient(Protocol):
    """Subset of the Ollama client used by this project."""

    def generate(
        self,
        model: str,
        prompt: str,
        *,
        stream: bool = False,
        keep_alive: str | int | None = None,
        options: dict[str, Any] | None = None,
    ) -> Any:
        """Generate text from a local model."""


class LocalModelRunner:
    """Run prompts against local Ollama models."""

    def __init__(self, client: OllamaClient | None = None) -> None:
        """Create a local model runner."""
        self._client = ollama.Client() if client is None else client

    def generate(self, model: str, prompt: str) -> str:
        """Return the local model response for a prompt."""
        response = self._client.generate(
            model=model,
            prompt=prompt,
            stream=False,
            keep_alive=OLLAMA_KEEP_ALIVE,
            options={
                "num_ctx": OLLAMA_NUM_CTX,
                "num_predict": OLLAMA_NUM_PREDICT,
            },
        )
        return _extract_response_text(response)

    def unload(self, model: str) -> None:
        """Unload a model from Ollama."""
        self._client.generate(
            model=model,
            prompt="",
            stream=False,
            keep_alive=0,
            options={"num_predict": 0},
        )


def _extract_response_text(response: object) -> str:
    if isinstance(response, dict):
        return str(response.get("response", ""))

    response_text = getattr(response, "response", None)
    if response_text is not None:
        return str(response_text)

    return str(response)
