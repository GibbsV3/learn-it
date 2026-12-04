# Contributing to Learn-it

## Local setup

Use the Python version pinned in [`.python-version`](.python-version). Create a virtual environment and install the dependencies from the repository root.

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### macOS and Linux

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

## Changes and verification

1. Use the [knowledge-base directory guide](docs/README.md) to find existing docs and choose where new docs belong. Use an [execution plan](docs/exec-plans/index.md) when work needs to be tracked across sessions or reviewed in stages.
2. Update the docs in the same change when you alter an interface, a setup step, or an architectural decision. Link new docs from their directory index.
3. Run `git diff --check` and the repository checks below. For Python changes, exercise the affected behavior when it has a runnable entry point. The [Lesson Engine smoke script](services/lesson-engine/README.md#run-the-openai-smoke-script) is optional and makes a live API request.
4. In the pull request, summarize the change, list the checks you ran, and note any verification gaps.

## Commit messages

Use Conventional Commits for repository commits and follow any applicable maintainer override. [Commit message guide](docs/references/conventional-commits.md)

## Repository checks

The [repository checks workflow](.github/workflows/checks.yml) checks Python syntax, internal Markdown links, and knowledge-base index coverage on pushes and pull requests. Run the same checks locally from the repository root with the virtual environment's interpreter.

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -B scripts/check_repository.py syntax
.\.venv\Scripts\python.exe -B scripts/check_repository.py links
.\.venv\Scripts\python.exe -B scripts/check_repository.py index
```

On macOS and Linux, use `.venv/bin/python` with the same arguments.

## Test coverage

Python application code under `services/` requires 100% line and branch coverage. Put `unittest` suites under `tests/`. The [coverage workflow](.github/workflows/coverage.yml) runs when service Python, tests, the Python version, or runtime dependencies change.

After installing the runtime and [development dependencies](requirements-dev.txt), run the suite and enforce the threshold locally with the same interpreter.

```powershell
.\.venv\Scripts\python.exe -B -m coverage run -m unittest discover -s tests
.\.venv\Scripts\python.exe -B -m coverage report
```
