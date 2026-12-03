# Reusable Python code

The `dspro` package separates reusable code from notebook orchestration. Configure the environment from the repository root using `python3 setup_env/create_env.py`; see the [notebook guide](../code/README.md).

| Module | Responsibility |
|---|---|
| `config.py` | Repository paths and shared random seed |
| `data.py` | Source loading and reproducible train/holdout split |
| `features.py` | Fitted preprocessing steps |
| `models.py` | Baseline and candidate model factories |
| `evaluation.py` | Metrics and JSON result persistence |
| `inference.py` | Model artifact persistence and shared prediction |

Develop and explain experiments in `code/`. Extract logic here when it is reused, needs independent verification, or will be called from the deployed product. Add meaningful tests as project behaviour emerges. Adapt the numeric regression starter to your actual data types and task.

The setup script adds this checkout's `src/` directory to the environment through a `.pth` file. Paths default to this checkout. Set `DSPRO_ROOT` to the data/artifact root when deploying elsewhere, and ensure the deployment environment can import `src/dspro/`. Configuration should refer to environment variables for credentials; never hard-code secrets. Deploy the preprocessing and model together with the feature schema and environment that produced them.
