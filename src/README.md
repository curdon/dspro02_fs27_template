# Reusable Python code

The `dspro` package separates reusable code from notebook orchestration. Install from the repository root using `python -m pip install -e '.[dev]'`; see the [notebook guide](../code/README.md).

| Module | Responsibility |
|---|---|
| `config.py` | Repository paths and shared random seed |
| `data.py` | Source loading and reproducible train/holdout split |
| `features.py` | Fitted preprocessing steps |
| `models.py` | Baseline and candidate model factories |
| `evaluation.py` | Metrics and JSON result persistence |
| `inference.py` | Model artifact persistence and shared prediction |

Develop and explain experiments in `code/`. Extract logic here when it is reused, needs independent verification, or will be called from the deployed product. Add meaningful tests as project behaviour emerges. Adapt the numeric regression starter to your actual data types and task.

Paths default to this checkout when installed in editable mode. Set `DSPRO_ROOT` to the data/artifact root when deploying an installed wheel. Configuration should refer to environment variables for credentials; never hard-code secrets. Deploy the preprocessing and model together with the feature schema and environment that produced them.
