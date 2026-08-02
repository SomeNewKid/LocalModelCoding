"""Result models for Local Model Coding benchmark runs."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class CriterionEvaluation:
    """Score and explanation for one evaluation criterion."""

    description: str
    awarded_points: int
    explanation: str


@dataclass(frozen=True)
class TestEvaluation:
    """Structured evaluation returned by the OpenAI evaluator."""

    score: int
    criteria: list[CriterionEvaluation]


@dataclass(frozen=True)
class TestRunResult:
    """Result for one model on one benchmark case."""

    case_id: str
    name: str
    prompt: str
    local_response: str
    evaluation: TestEvaluation
    response_elapsed_seconds: float

    @property
    def normalized_score(self) -> float:
        """Return this test score normalized to a ten-point scale."""
        return self.evaluation.score / 10


@dataclass(frozen=True)
class ModelRunSummary:
    """Summary for one model across all benchmark cases."""

    model: str
    tests: list[TestRunResult]
    response_elapsed_seconds: float

    @property
    def score_percentage(self) -> int:
        """Return the average test score as a whole-number percentage."""
        if not self.tests:
            return 0

        total_score = sum(test.evaluation.score for test in self.tests)
        return round(total_score / len(self.tests))


@dataclass(frozen=True)
class RunSummary:
    """Summary for all models in a benchmark run."""

    models: list[ModelRunSummary] = field(default_factory=list)
