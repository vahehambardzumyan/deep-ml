import numpy as np

def flatten(A: np.ndarray) -> np.ndarray:
    """Row-major flatten of 2-D array A without reshape/ravel."""
    flat = [A[i][j] for i in range(len(A))  for j in range(len(A[i])) ]
    return flat
