import numpy as np

def diff(a: np.ndarray) -> np.ndarray:
    """out[0]=a[0]; out[i]=a[i]-a[i-1] for i>0."""
    new = np.empty_like(a)
    new[0] = a[0]
    new[1:] = a[1:] - a[:-1]
    return np.array(new)
