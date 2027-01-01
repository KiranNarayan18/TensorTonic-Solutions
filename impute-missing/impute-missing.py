import numpy as np

def impute_missing(X: list, strategy: str = "mean") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as X.
    """
    # Write code here
    X = np.asarray(X)
    if strategy == 'mean':
        col = np.nanmean(X, axis=0)
    elif strategy == 'median':
        col = np.nanmedian(X, axis=0)

    col = np.nan_to_num(col, nan=0.0)

    return np.where(np.isnan(X), col, X)