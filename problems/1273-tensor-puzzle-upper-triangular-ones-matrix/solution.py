import numpy as np

def triu_ones(n: int) -> np.ndarray:
    """n x n upper-triangular matrix of ones (including diagonal)."""
    rows = np.arange(n).reshape(-1,1)
    collumns = np.arange(n).reshape(1,-1)
    return (rows<=collumns).astype(np.float64)
