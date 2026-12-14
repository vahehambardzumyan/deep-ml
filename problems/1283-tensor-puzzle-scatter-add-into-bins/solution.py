import numpy as np

def scatter_add(values: np.ndarray, indices: np.ndarray, n_bins: int) -> np.ndarray:
    """Sum values into bins given by indices."""
    bins = np.arange(n_bins)
    mask = bins == indices[:, None]
    masked = values[:, None] * mask
    return np.sum(masked, axis=0)
    
