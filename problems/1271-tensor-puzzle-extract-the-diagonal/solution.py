import numpy as np

def diag(A: np.ndarray) -> np.ndarray:
    """Return the main diagonal of square matrix A."""
    new_A = [A[i][j] for i in range(len(A)) for j in range(len(A[i])) if i == j]

    return np.array(new_A)
