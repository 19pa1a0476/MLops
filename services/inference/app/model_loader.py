from typing import Sequence


# Placeholder scorer until model loading from MLflow is wired.
def score(features: Sequence[float]) -> float:
    return float(sum(features) / len(features))