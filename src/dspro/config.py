"""Shared paths and reproducibility settings; independent of notebook cwd."""

import os
from pathlib import Path

# The environment setup exposes src/ directly from this checkout. Set DSPRO_ROOT
# explicitly when deploying with data or artifacts outside the checkout.
PROJECT_ROOT = Path(os.environ.get("DSPRO_ROOT", Path(__file__).resolve().parents[2])).resolve()
DATA_DIR = PROJECT_ROOT / "data"
ARTIFACT_DIR = PROJECT_ROOT / "artifacts"
MODEL_PATH = ARTIFACT_DIR / "models" / "model.joblib"
RANDOM_STATE = 42
