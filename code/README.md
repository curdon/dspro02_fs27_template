# Notebook development

Use notebooks for questions, experiments, plots and explanations. Move reusable loading, transformations, model definitions, evaluation and inference into the `dspro` package in [`src/`](../src/README.md). Notebooks should import functions rather than copy their implementations. The future application should import the same modules.

## Setup

From the repository root, with Python 3.11 or later:

```bash
python3 setup_env/create_env.py
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m jupyterlab
```

Select **Python (dspro)** as the notebook kernel. In Azure ML Studio, run the setup script in the compute instance terminal, then select that kernel; launching JupyterLab separately is optional. See the [environment guide](../setup_env/README.md) for dependency maintenance, alternate environments and version snapshots. The setup script configures the environment to import from `src/`, making imports work from the repository root or `code/`, without changing `sys.path`. After editing Python modules, restart the kernel and run all cells (or use IPython autoreload during development).

## Notebook sequence

| Notebook | Purpose | Main README connection |
|---|---|---|
| [01_data_understanding](01_data_understanding.ipynb) | Inspect sources, quality and distributions | System Architecture / Data Sources |
| [02_baseline_and_training](02_baseline_and_training.ipynb) | Train a baseline and candidate pipeline | Model and Data Pipeline / MLOps |
| [03_model_evaluation](03_model_evaluation.ipynb) | Compare models and record metrics | Model Evaluation |
| [04_inference](04_inference.ipynb) | Exercise the shared prediction path | Deployment |

Run in order for the first walkthrough. Each notebook loads its own inputs; notebooks 03 and 04 consume the model artifact written by 02. The offline scikit-learn diabetes dataset makes the example executable without credentials or data downloads. It is a regression demonstration only: replace it, the metrics and the model with choices appropriate to your sustainability project. Notebook 01's histogram requires displaying plots in Jupyter.

## Working conventions

- Start each experiment with a question, linked backlog issue and success criterion; end with findings and a decision.
- Keep preparation inside a fitted pipeline to avoid learning transformations from validation or test data.
- Store local source data in `data/raw/`, derived data in `data/processed/`, and generated models, metrics and figures in `artifacts/`. These directories are ignored except for their placeholders. Use versioned external storage or an experiment tracker for shared artifacts; record references and access instructions.
- Before a review, restart the kernel and run all cells in order. Clear outputs before committing if they contain sensitive data or large generated content.
- Record the data and split version, commit, parameters, seed, metrics, resource use and environment for a reproducible experiment. The dependency ranges in `setup_env/requirements.txt` are a starting point; record exact installed versions as described in the environment guide.
- Link evidence from sprint reports. Add notebooks for meaningful new experiments; keep reusable logic in `src/dspro/`.

## Agile project setup

Use the [DSPRO2 template project](https://github.com/orgs/aimldspro2/projects/1) as the starting point for your team's GitHub Project. Copy it to the appropriate team or organization account if available, link the team repository, invite coaches, and put the resulting **team board URL** in the main README. The linked template's current fields and permissions could not be inspected when preparing this scaffold; adapt the following suggestions to the supplied board.

Maintain user stories, research experiments, tasks, priorities, owners, acceptance criteria and sprint assignments on the board. A suggested flow is **Backlog → Ready → In progress → In review → Done**. At sprint planning, select issues against the sprint goal. During review, link pull requests, notebooks, tracker runs and product increments; apply the team's Definition of Done. Record review outcomes and one process improvement in the README sprint report.

Reference: [DSPRO1 HS26 template](https://github.com/curdon/dspro01_hs26_template). Its contents could not be retrieved when preparing this scaffold; this layout follows the local DSPRO2 report structure and notebook-first requirement.
