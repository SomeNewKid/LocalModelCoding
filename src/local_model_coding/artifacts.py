"""Artifact writing for benchmark runs."""

from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass
from datetime import datetime
from pathlib import Path

from .results import RunSummary, TestRunResult


@dataclass(frozen=True)
class RunArtifactPaths:
    """Important paths created for a benchmark run."""

    run_path: Path
    summary_path: Path


def create_run_paths(runs_root: Path) -> RunArtifactPaths:
    """Create a timestamped run directory and return its paths."""
    timestamp = datetime.now().strftime("run-%Y-%m-%d-%H-%M-%S")
    run_path = runs_root / timestamp
    suffix = 2
    while run_path.exists():
        run_path = runs_root / f"{timestamp}-{suffix}"
        suffix += 1

    run_path.mkdir(parents=True)
    return RunArtifactPaths(
        run_path=run_path,
        summary_path=run_path / "summary.json",
    )


def write_test_artifacts(
    run_path: Path,
    model: str,
    test_result: TestRunResult,
) -> None:
    """Write prompt, local response, and structured evaluation for one test."""
    test_path = run_path / _sanitize_path_part(model) / test_result.case_id
    test_path.mkdir(parents=True, exist_ok=True)
    _write_text(test_path / "prompt.md", test_result.prompt)
    _write_text(test_path / "local-response.txt", test_result.local_response)
    _write_json(test_path / "openai-evaluation.json", asdict(test_result.evaluation))


def write_summary(paths: RunArtifactPaths, summary: RunSummary) -> None:
    """Write the run summary JSON artifact."""
    _write_json(paths.summary_path, _summary_to_dict(summary))


def _summary_to_dict(summary: RunSummary) -> dict[str, object]:
    return {
        "models": [
            {
                "model": model.model,
                "response_elapsed_seconds": model.response_elapsed_seconds,
                "score": model.score_percentage,
                "tests": [
                    {
                        "case_id": test.case_id,
                        "name": test.name,
                        "response_elapsed_seconds": test.response_elapsed_seconds,
                        "score": test.evaluation.score,
                        "normalized_score": test.normalized_score,
                    }
                    for test in model.tests
                ],
            }
            for model in summary.models
        ]
    }


def _sanitize_path_part(value: str) -> str:
    sanitized = re.sub(r'[<>:"/\\|?*\s]+', "-", value.strip())
    return sanitized.strip(".-") or "model"


def _write_text(path: Path, content: str) -> None:
    path.write_text(content, encoding="utf-8")


def _write_json(path: Path, data: object) -> None:
    path.write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
