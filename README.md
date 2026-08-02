# Local Model Coding

Local Model Coding is a Python command-line workbench for evaluating local
language models on coding tasks. It sends a fixed set of coding prompts to
configured Ollama models, then asks an OpenAI-hosted evaluator model to score
each response against a detailed rubric.

> [!WARNING]
> This is an experimental project and should not be considered production-ready.

The project was created to compare which local models are useful for practical
coding work on modest hardware. Unlike some related sample projects, this
workbench does not use AI agents or tool calling. Each benchmark case is a
single direct prompt to the local model, followed by a structured evaluation
from the online evaluator.

## What It Does

The CLI runs each configured local model through six coding task categories:

- Code generation from scratch.
- Bug diagnosis and repair.
- Code completion within an existing design.
- Refactoring without behavior changes.
- Test generation for supplied code.
- Code explanation and review.

For each model and task, the application:

- prints the model name and test name as progress output
- sends the task prompt directly to Ollama
- records the local model response
- sends the prompt, response, and scoring rubric to the OpenAI evaluator
- records a structured evaluation with a total score and criterion feedback
- prints a final table of normalized category scores

The OpenAI evaluation for each test includes:

- `score`: an integer from `0` to `100`
- `criteria`: scored rubric items containing a description, awarded points, and
  an explanation

The category columns in the final table are normalized to `/10`. The overall
model score is the average of the six `0` to `100` test scores.

## Requirements

- Python 3.11.
- PowerShell on Windows.
- An `OPENAI_API_KEY` environment variable for OpenAI evaluator calls.
- Ollama installed and running for local-model runs.
- Any local Ollama models listed in `src/local_model_coding/config.py`.

Install Ollama models before running the benchmark. For example:

```powershell
ollama pull gemma4:12b
ollama pull granite3.3:8b
ollama pull qwen3:4b
```

## Setup

Create the virtual environment and install the project with development
dependencies:

```powershell
.\scripts\setup-dev.ps1
```

The setup script expects Python 3.11 at the path configured in
`scripts\setup-dev.ps1`.

## Running

Run the configured benchmark from the repository root:

```powershell
.\.venv\Scripts\python.exe -m local_model_coding
```

Run without calling Ollama or OpenAI:

```powershell
.\.venv\Scripts\python.exe -m local_model_coding --dry-run
```

Evaluate one or more specific models without editing configuration:

```powershell
.\.venv\Scripts\python.exe -m local_model_coding --model qwen3:4b --model granite3.3:8b
```

Use a different run-artifact directory:

```powershell
.\.venv\Scripts\python.exe -m local_model_coding --runs-root .runs-gemma
```

The command prints progress as each model and test starts, then prints a summary
table such as:

```text
Model | Elapsed | Score | Code generation from scratch | Bug diagnosis and repair | Code completion within an existing design | Refactoring without behavior changes | Test generation for supplied code | Code explanation and review
------|---------|-------|----------------------------|------------------------|-----------------------------------------|------------------------------------|---------------------------------|---------------------------
qwen3:4b | 18:42 | 73% | 7.8/10 | 7.1/10 | 6.5/10 | 8/10 | 6.9/10 | 7.5/10
```

`Elapsed` measures only the time spent waiting for the local model responses. It
does not include the time spent by the OpenAI evaluator.

## Output

Each run creates a timestamped folder under `.runs`:

```text
.runs/
  run-YYYY-MM-DD-HH-MM-SS/
    summary.json
    model-name/
      code-generation/
        prompt.md
        local-response.txt
        openai-evaluation.json
      bug-diagnosis/
      code-completion/
      refactoring/
      test-generation/
      code-explanation/
```

The `summary.json` file contains model-level scores and per-test scores. Each
`openai-evaluation.json` file contains the structured evaluator response for one
model on one benchmark case.

## Configuration

Model lists and runtime settings are configured in:

```text
src/local_model_coding/config.py
```

The active `LOCAL_MODELS` tuple controls which models run by default. The file
also contains named model groups for Granite, Qwen, Gemma, Llama, Ministral,
Phi, SmolLM, DeepSeek, Falcon, Exaone, Olmo, Tulu, AI21, and OpenAI-compatible
local models.

Ollama generation settings are also configured there:

```python
OLLAMA_KEEP_ALIVE = "20m"
OLLAMA_NUM_CTX = 8192
OLLAMA_NUM_PREDICT = 4096
```

Each local model is explicitly unloaded after its benchmark cases finish.

## Development Checks

Run formatting, linting, type checking, and tests:

```powershell
.\scripts\check.ps1
```

This runs:

- `ruff format .`
- `ruff check .`
- `pyright`
- `pytest`

## Project Structure

```text
src/local_model_coding/
  __main__.py          Package entry point for python -m local_model_coding
  cli.py               Command-line interface and summary-table output
  config.py            Configured models and Ollama/OpenAI settings
  cases.py             Benchmark prompts and scoring rubrics
  local_model.py       Direct Ollama generation and unload calls
  openai_evaluator.py  OpenAI structured evaluator
  runner.py            End-to-end benchmark orchestration
  artifacts.py         Run-folder and artifact writing
  results.py           Shared result models

tests/
  test_local_model.py
  test_smoke.py

scripts/
  setup-dev.ps1
  check.ps1
```

## Notes

The benchmark intentionally evaluates more than code syntax. The rubrics score
requirement following, edge-case handling, design preservation, behavior
preservation, meaningful test coverage, and review quality.

Local model runs can be slow, especially on CPU-only or partially offloaded
hardware. Larger contexts and larger output limits can make individual prompts
take much longer. OpenAI evaluator calls may incur usage costs.

The evaluator is model-driven, so natural-language explanations can vary between
runs. Prompts, rubrics, configured model lists, and runtime settings are kept in
code so repeated runs remain comparable.

## Third-Party Notices

This project has direct runtime dependencies on third-party Python packages,
including `ollama` and `openai`. See each package's PyPI license metadata for
full license and notice terms.

## License

GNU General Public License v3.0. See the `LICENSE` file for details.
