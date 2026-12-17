# niPlayground

A set of benchmarks pertaining to neuroimaging analysis tasks to test models and agent harnesses. 

## Usage

Set up the environment once with [uv](https://docs.astral.sh/uv/), then run the command through it:

```bash
uv sync
uv run niPlayground --all nibuild
uv run niPlayground --construction --security none nibuild
uv run niPlayground --optimization nibuild --models claude-opus-5-5,claude-haiku-5-5
```

Each experiment prints a matrix with the harnesses (`none`, `brain-researcher`, `nibuild`) as rows and the models as columns. The experiments are `--construction`, `--security`, `--error-handling`, `--optimization` and `--robustness`; `--all` runs every one.

The tasks are placeholders for now, so every cell prints as `--`. To implement one, return a score from its function in `src/niplayground/categories.py`.

Run the tests with `uv run python -m unittest discover -s tests`.
