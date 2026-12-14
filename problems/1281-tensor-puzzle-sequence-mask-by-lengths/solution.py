import numpy as np

def sequence_mask(values: np.ndarray, lengths: np.ndarray) -> np.ndarray:
    """Zero out positions j >= lengths[i] in each row i."""
    batch , seq  = values.shape

    positions = np.arange(seq)
    mask =  positions < lengths[:,None]

    return np.where(mask, values, 0)
