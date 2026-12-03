"""Model factories shared by experiments and reproducible training."""

from sklearn.dummy import DummyRegressor
from sklearn.linear_model import Ridge
from sklearn.pipeline import Pipeline

from dspro.features import build_preprocessor


def build_baseline() -> DummyRegressor:
    """Predict the training target mean as a simple comparison."""
    return DummyRegressor(strategy="mean")


def build_model(alpha: float = 1.0) -> Pipeline:
    """Create an unfitted model; transformations learn only during fit()."""
    return Pipeline([
        ("features", build_preprocessor()),
        ("regressor", Ridge(alpha=alpha)),
    ])
