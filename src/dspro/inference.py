"""Persist and load the complete preprocessing + prediction pipeline."""

from pathlib import Path

import joblib

from dspro.config import MODEL_PATH


def save_model(model, path: Path = MODEL_PATH) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, path)


def load_model(path: Path = MODEL_PATH):
    """Load only trusted artifacts: joblib files can execute arbitrary code."""
    if not path.is_file():
        raise FileNotFoundError(f"Train and save a model in notebook 02 first: {path}")
    return joblib.load(path)


def predict(model, features):
    """Pass features with the same columns and types used during training."""
    return model.predict(features)
