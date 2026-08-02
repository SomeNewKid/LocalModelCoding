"""Command-line interface for Local Model Coding."""

from __future__ import annotations

import argparse
from pathlib import Path

from .cases import BENCHMARK_CASES
from .config import LOCAL_MODELS, OPENAI_EVALUATOR_MODEL
from .results import RunSummary, TestRunResult
from .runner import run_benchmark


def main(argv: list[str] | None = None) -> int:
    """Run the command-line interface."""
    args = _parse_args(argv)
    models = tuple(args.model) if args.model else LOCAL_MODELS
    paths, summary = run_benchmark(
        Path(args.runs_root),
        models,
        evaluator_model=args.evaluator_model,
        dry_run=args.dry_run,
        progress_callback=_print_model_progress,
        test_progress_callback=_print_test_progress,
    )
    print(f"Mode: {'dry-run' if args.dry_run else 'end-to-end'}")
    print(f"Run folder: {paths.run_path}")
    print(f"Summary JSON: {paths.summary_path}")
    print("")
    _print_run_summary(summary)
    return 0


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="python -m local_model_coding",
        description="Benchmark local Ollama models on coding tasks.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Create placeholder artifacts without calling Ollama or OpenAI.",
    )
    parser.add_argument(
        "--runs-root",
        default=".runs",
        help="Directory where timestamped run folders are created.",
    )
    parser.add_argument(
        "--model",
        action="append",
        help=(
            "Ollama model to evaluate. Repeat for multiple models. "
            "Defaults to the configured LOCAL_MODELS list."
        ),
    )
    parser.add_argument(
        "--evaluator-model",
        default=OPENAI_EVALUATOR_MODEL,
        help="OpenAI model used to evaluate local model responses.",
    )
    return parser.parse_args(argv)


def _print_model_progress(model: str) -> None:
    print(model, flush=True)


def _print_test_progress(test_name: str) -> None:
    print(test_name, flush=True)


def _print_run_summary(summary: RunSummary) -> None:
    case_names = [benchmark_case.name for benchmark_case in BENCHMARK_CASES]
    print(_build_summary_header(case_names))
    print(_build_summary_divider(case_names))
    for model_summary in summary.models:
        score_cells = [
            _format_test_score(model_summary.tests, case_name)
            for case_name in case_names
        ]
        print(
            " | ".join(
                (
                    model_summary.model,
                    _format_elapsed(model_summary.response_elapsed_seconds),
                    f"{model_summary.score_percentage}%",
                    *score_cells,
                )
            )
        )


def _build_summary_header(case_names: list[str]) -> str:
    return " | ".join(("Model", "Elapsed", "Score", *case_names))


def _build_summary_divider(case_names: list[str]) -> str:
    dividers = ["------", "---------", "-------"]
    dividers.extend("-" * max(3, len(case_name)) for case_name in case_names)
    return "|".join(dividers)


def _format_test_score(tests: list[TestRunResult], case_name: str) -> str:
    for test in tests:
        if test.name == case_name:
            score = test.normalized_score
            if score.is_integer():
                return f"{score:.0f}/10"

            return f"{score:.1f}/10"

    return "-"


def _format_elapsed(elapsed_seconds: float) -> str:
    rounded_seconds = round(elapsed_seconds)
    minutes, seconds = divmod(rounded_seconds, 60)
    return f"{minutes:02}:{seconds:02}"
