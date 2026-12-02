import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    var = np.var(np.asarray(x, dtype=float), ddof=1)
    return {"variance": var, "standard_deviation": np.sqrt(var)}