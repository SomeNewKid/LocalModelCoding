"""Benchmark run orchestration."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path
from time import perf_counter

from .artifacts import (
    RunArtifactPaths,
    create_run_paths,
    write_summary,
    write_test_artifacts,
)
from .cases import BENCHMARK_CASES, BenchmarkCase
from .local_model import LocalModelRunner
from .openai_evaluator import OpenAIEvaluator
from .results import (
    CriterionEvaluation,
    ModelRunSummary,
    RunSummary,
    TestEvaluation,
    TestRunResult,
)

ModelProgressCallback = Callable[[str], None]
TestProgressCallback = Callable[[str], None]


class DryRunLocalModelRunner:
    """Deterministic local-model substitute for development checks."""

    def generate(self, model: str, prompt: str) -> str:
        """Return a placeholder response without calling Ollama."""
        return (
            "def analyse_temperatures(values):\n"
            "    valid = [v for v in values if type(v) in (int, float)]\n"
            "    if not valid:\n"
            "        return None\n"
            "    return {\n"
            '        "minimum": min(valid),\n'
            '        "maximum": max(valid),\n'
            '        "average": round(sum(valid) / len(valid), 2),\n'
            '        "below_zero": sum(1 for v in valid if v < 0),\n'
            '        "count": len(valid),\n'
            "    }\n"
        )

    def unload(self, model: str) -> None:
        """No-op unload for dry-run mode."""


class DryRunEvaluator:
    """Deterministic evaluator substitute for development checks."""

    def evaluate(
        self, benchmark_case: BenchmarkCase, local_response: str
    ) -> TestEvaluation:
        """Return a placeholder perfect evaluation without calling OpenAI."""
        return TestEvaluation(
            score=100,
            criteria=[
                CriterionEvaluation(
                    description="Dry-run placeholder evaluation",
                    awarded_points=10,
                    explanation=(
                        "Dry-run mode does not call OpenAI; this score only "
                        "verifies artifact and summary generation."
                    ),
                )
            ],
        )


def run_benchmark(
    runs_root: Path,
    models: tuple[str, ...],
    *,
    evaluator_model: str,
    dry_run: bool = False,
    progress_callback: ModelProgressCallback | None = None,
    test_progress_callback: TestProgressCallback | None = None,
) -> tuple[RunArtifactPaths, RunSummary]:
    """Run all configured benchmark cases for all configured models."""
    paths = create_run_paths(runs_root)
    local_runner = DryRunLocalModelRunner() if dry_run else LocalModelRunner()
    evaluator = DryRunEvaluator() if dry_run else OpenAIEvaluator(evaluator_model)
    summaries: list[ModelRunSummary] = []

    for model in models:
        if progress_callback is not None:
            progress_callback(model)

        model_summary = _run_model_benchmark(
            paths,
            model,
            local_runner,
            evaluator,
            test_progress_callback,
        )
        summaries.append(model_summary)
        write_summary(paths, RunSummary(models=summaries))

    summary = RunSummary(models=summaries)
    write_summary(paths, summary)
    return paths, summary


def _run_model_benchmark(
    paths: RunArtifactPaths,
    model: str,
    local_runner: LocalModelRunner | DryRunLocalModelRunner,
    evaluator: OpenAIEvaluator | DryRunEvaluator,
    test_progress_callback: TestProgressCallback | None,
) -> ModelRunSummary:
    test_results: list[TestRunResult] = []
    total_response_elapsed_seconds = 0.0

    try:
        for benchmark_case in BENCHMARK_CASES:
            if test_progress_callback is not None:
                test_progress_callback(benchmark_case.name)

            started_at = perf_counter()
            local_response = local_runner.generate(model, benchmark_case.prompt)
            response_elapsed_seconds = perf_counter() - started_at
            total_response_elapsed_seconds += response_elapsed_seconds

            evaluation = evaluator.evaluate(benchmark_case, local_response)
            test_result = TestRunResult(
                case_id=benchmark_case.case_id,
                name=benchmark_case.name,
                prompt=benchmark_case.prompt,
                local_response=local_response,
                evaluation=evaluation,
                response_elapsed_seconds=response_elapsed_seconds,
            )
            write_test_artifacts(paths.run_path, model, test_result)
            test_results.append(test_result)
    finally:
        local_runner.unload(model)

    return ModelRunSummary(
        model=model,
        tests=test_results,
        response_elapsed_seconds=total_response_elapsed_seconds,
    )
