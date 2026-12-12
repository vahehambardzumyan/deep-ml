import numpy as np

def eye(n: int) -> np.ndarray:
    """n x n identity matrix without np.eye."""
    rows = np.arange(n).reshape(-1,1)
    collumns = np.arange(n).reshape(1,-1)
    return (rows == collumns).astype(np.float64)
