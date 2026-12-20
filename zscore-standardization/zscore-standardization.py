import numpy as np

def zscore_standardize(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns population Z-scores as a NumPy array matching the shape of X.
    """
    # Write code here
    x = np.asarray(X)

    x_mean = np.mean(x, axis=axis, keepdims=True)
    # var = np.mean((x-x_mean)**2, axis=axis, keepdims=True)
    # std_dev = np.sqrt(var)

    std_dev = np.std(x, axis=axis, keepdims=True)
    std_dev = np.where(std_dev>eps, std_dev, 1.0)
        
    z = (x - x_mean) / std_dev 

    return z

    