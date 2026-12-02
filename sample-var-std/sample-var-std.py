import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    x = np.asarray(x, dtype=float)
    x_mean = np.mean(x)
    var = sum([(i-x_mean)**2 for i in x]) / (x.size-1)
    
    # var = np.var(, ddof=1)
    return {"variance": var, "standard_deviation": np.sqrt(var)}