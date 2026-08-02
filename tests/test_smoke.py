"""Smoke tests for the Local Model Coding CLI."""

from local_model_coding.cases import BENCHMARK_CASES
from local_model_coding.cli import main


def test_cli_dry_run_creates_summary(tmp_path, capsys) -> None:
    """Verify dry-run mode creates artifacts and prints a summary."""
    exit_code = main(
        [
            "--dry-run",
            "--runs-root",
            str(tmp_path),
            "--model",
            "dry-run-model",
        ]
    )

    captured = capsys.readouterr()

    assert exit_code == 0
    assert "dry-run-model" in captured.out
    assert BENCHMARK_CASES[0].name in captured.out
    assert "summary.json" in captured.out
