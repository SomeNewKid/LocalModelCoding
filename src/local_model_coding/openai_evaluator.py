"""OpenAI-backed scoring for local coding model responses."""

from __future__ import annotations

import json
from typing import Any

from openai import OpenAI

from .cases import BenchmarkCase
from .config import OPENAI_EVALUATOR_MODEL
from .results import CriterionEvaluation, TestEvaluation


class OpenAIEvaluator:
    """Evaluate local model coding responses with an online GPT model."""

    def __init__(
        self,
        model: str = OPENAI_EVALUATOR_MODEL,
        client: OpenAI | None = None,
    ) -> None:
        """Create an evaluator."""
        self._model = model
        self._client = OpenAI() if client is None else client

    def evaluate(
        self, benchmark_case: BenchmarkCase, local_response: str
    ) -> TestEvaluation:
        """Evaluate one local model response."""
        response = self._client.responses.create(
            model=self._model,
            instructions=_EVALUATOR_INSTRUCTIONS,
            input=_build_evaluation_prompt(benchmark_case, local_response),
            text={
                "format": {
                    "type": "json_schema",
                    "name": "coding_test_evaluation",
                    "schema": _EVALUATION_SCHEMA,
                    "strict": True,
                }
            },
        )
        return _parse_evaluation_response(_extract_output_text(response))


_EVALUATOR_INSTRUCTIONS = (
    "You are evaluating a coding response produced by a local language model. "
    "Use only the original request, the local model response, and the supplied "
    "rubric. Do not execute code or create tests. Return only structured JSON "
    "matching the schema."
)

_EVALUATION_SCHEMA: dict[str, Any] = {
    "type": "object",
    "additionalProperties": False,
    "properties": {
        "score": {
            "type": "integer",
            "minimum": 0,
            "maximum": 100,
        },
        "criteria": {
            "type": "array",
            "minItems": 1,
            "items": {
                "type": "object",
                "additionalProperties": False,
                "properties": {
                    "description": {"type": "string"},
                    "awarded_points": {
                        "type": "integer",
                        "minimum": 0,
                        "maximum": 10,
                    },
                    "explanation": {"type": "string"},
                },
                "required": [
                    "description",
                    "awarded_points",
                    "explanation",
                ],
            },
        },
    },
    "required": [
        "score",
        "criteria",
    ],
}


def build_structured_evaluation(
    *,
    score: int,
    criteria: list[CriterionEvaluation],
) -> TestEvaluation:
    """Create a validated evaluation object."""
    return TestEvaluation(
        score=max(0, min(100, score)),
        criteria=[
            CriterionEvaluation(
                description=criterion.description,
                awarded_points=max(0, min(10, criterion.awarded_points)),
                explanation=criterion.explanation,
            )
            for criterion in criteria
        ],
    )


def _build_evaluation_prompt(
    benchmark_case: BenchmarkCase,
    local_response: str,
) -> str:
    return (
        "Original coding request:\n"
        "```text\n"
        f"{benchmark_case.prompt}\n"
        "```\n\n"
        "Local language model response:\n"
        "```text\n"
        f"{local_response}\n"
        "```\n\n"
        "Scoring rubric:\n"
        f"{benchmark_case.evaluation_rubric}\n\n"
        "Return JSON with `score` and `criteria`. The `criteria` list must "
        "contain one item for each scored criterion in the rubric. Each item "
        "must include the criterion description, awarded integer points from "
        "0 to 10, and an explanation justifying the score."
    )


def _parse_evaluation_response(response_text: str) -> TestEvaluation:
    data = json.loads(response_text)
    criteria = [
        CriterionEvaluation(
            description=str(item["description"]),
            awarded_points=int(item["awarded_points"]),
            explanation=str(item["explanation"]),
        )
        for item in data["criteria"]
    ]
    return build_structured_evaluation(
        score=int(data["score"]),
        criteria=criteria,
    )


def _extract_output_text(response: object) -> str:
    output_text = getattr(response, "output_text", None)
    if output_text is not None:
        return str(output_text)

    return str(response)
