import numpy as np

def cumsum(a: np.ndarray) -> np.ndarray:
    """Inclusive cumulative sum of 1-D array a without np.cumsum."""
    rows = np.arange(len(a)).reshape(-1,1)
    collums = np.arange(len(a)).reshape(1,-1)
    matrix = a * (rows>=collums)
    res = [sum(i) for i in matrix ]

    return res
