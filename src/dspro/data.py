"""Load and split data. Replace the demo loader with your project's source."""

import pandas as pd
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split

from dspro.config import RANDOM_STATE


def load_data() -> tuple[pd.DataFrame, pd.Series]:
    """Return features and a regression target from an offline demo dataset.

    This medical demo is only a technical smoke example, not a proposed
    sustainability project. Document your real data's access and license.
    """
    data = load_diabetes(as_frame=True)
    return data.data, data.target


def split_data(features: pd.DataFrame, target: pd.Series):
    """Reserve a reproducible holdout; adapt for temporal/grouped data."""
    return train_test_split(
        features, target, test_size=0.2, random_state=RANDOM_STATE
    )
