# Development environment

Use a dedicated virtual environment for each checkout. Python's built-in `venv` creates it; pip installs the libraries from `requirements.txt`, and ipykernel makes it available to notebooks. This works locally and on an Azure ML compute instance with Python 3.11 or later installed.

## 1. Check Python and open the repository

Clone the repository, then open a terminal in its root directory (the directory containing `code/`, `src/` and `setup_env/`). In Azure ML, use a terminal on your running compute instance and navigate to the cloned repository.

Check that Python 3.11 or later is available:

```bash
python3 --version
```

On Windows, use `py -3.11 --version` or select a newer installed Python. If `python3` is unavailable but `python` points to a suitable version, use `python` in the commands below.

## 2. Create the environment

From the repository root, run:

```bash
python3 setup_env/create_env.py
```

On Windows, use `py -3.11 setup_env/create_env.py` (or a newer installed Python). The interpreter running this script determines the new environment's Python version; the script does not download Python. Package installation requires access to a package index.

The script creates `.venv/`, installs `setup_env/requirements.txt`, checks dependency compatibility, makes `src/` importable, and registers **Python (dspro)**. Select that kernel in your notebook editor. In Azure ML, run this in the compute instance terminal and select the kernel on the same instance. You do not need to launch another Jupyter server when using Azure ML Studio.

## 3. Activate the environment and open notebooks

For local development, activate the environment in each new terminal session.

**macOS / Linux:**

```bash
source .venv/bin/activate
```

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```bat
.venv\Scripts\activate.bat
```

Then launch JupyterLab:

```bash
python -m jupyterlab
```

Open `code/01_data_understanding.ipynb` and select **Python (dspro)**. In Azure ML Studio, open the notebook directly and select the registered kernel on the compute instance; terminal activation does not select a notebook's kernel.

## 4. Verify the environment

Run this cell in the notebook:

```python
import sys
import dspro
import pandas as pd
import sklearn

print("Python:", sys.executable)
print("Project package:", dspro.__file__)
print("pandas:", pd.__version__)
print("scikit-learn:", sklearn.__version__)
```

The Python path should point inside this checkout's `.venv` and the package path should point to `src/dspro/`. In an activated terminal, check dependency compatibility with:

```bash
python -m pip check
```

Then run the notebooks in the [documented order](../code/README.md#notebook-sequence).

## 5. Return to work or update the environment

For a later session, repeat step 3; environment creation is only needed initially or when updating dependencies. Run `deactivate` to leave the environment in your terminal. Stop JupyterLab with Ctrl+C in the terminal that launched it when you finish local work.

The script also works when called using an absolute path from another directory. Rerun it after changing dependencies. It reuses an existing virtual environment and installs requirements; it does not remove obsolete packages or recreate the environment. Use a fresh directory when you need a clean environment:

```bash
python3 setup_env/create_env.py --env-dir .venv-clean --kernel-name dspro-clean
```

Custom environment directories should be ignored by Git or placed outside the repository. Kernel names are per user; use a different name for separate checkouts. Re-registering the same name updates that kernel to point to this environment. `--no-kernel` skips registration.

## Troubleshooting

| Symptom | Action |
|---|---|
| Python version is below 3.11 | Run the script with an installed Python 3.11 or later. For an existing environment with an older interpreter, choose a fresh environment directory. |
| `No module named venv` or `ensurepip` fails | Install the venv support package matching your Python distribution, or ask the compute administrator to provide it. |
| Installation fails downloading packages | Check package-index access and connectivity, then rerun the setup script. |
| `No module named dspro` in a notebook | Select **Python (dspro)**, restart the kernel and rerun the verification cell. If needed, rerun setup to configure the source path. |
| The kernel is missing | Refresh the notebook editor after setup and confirm you are using the compute instance on which setup ran. |
| PowerShell blocks activation | Use Command Prompt activation or invoke `.venv\Scripts\python.exe` directly; activation is optional. |

## Where to maintain libraries

Maintain all data science and notebook libraries in [`requirements.txt`](requirements.txt). Add one package per line with an appropriate version constraint, then rerun the setup script.

The setup script writes a small `dspro_source.pth` file inside the virtual environment's `site-packages` directory. It points to this checkout's `src/`, so notebooks can import `dspro` from any working directory and changes to Python files remain available during development. Restart the kernel after editing imported modules. Rerun setup if you move the checkout. Installing requirements alone installs third-party libraries; run the setup script to also configure source imports and the notebook kernel.

The current version ranges allow compatible updates; they do not reproduce exact versions. Once a team has validated its environment, capture a platform-specific package snapshot from that environment, for example on Linux/Azure ML:

```bash
python -m pip freeze > setup_env/requirements-linux.lock.txt
```

Commit and review that file. To replay it, first create the environment using the setup script, then activate it and run:

```bash
python -m pip install -r setup_env/requirements-linux.lock.txt
python -m pip check
```

Record the Python version and platform alongside the snapshot. A pip freeze snapshot records installed package versions, not Python, OS libraries, GPU drivers or build tools. Define those separately when adding Azure ML training jobs or deployment environments. Do not commit `.venv/` or credentials for private package indexes.

References: [Python virtual environments](https://docs.python.org/3.11/library/venv.html), [Azure ML terminals and kernels](https://learn.microsoft.com/en-us/azure/machine-learning/how-to-access-terminal?view=azureml-api-2).
