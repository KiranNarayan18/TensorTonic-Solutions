import numpy as np

def clip_gradients(g: list, max_norm: float) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as g.
    """
    # Write code here
    g = np.asarray(g)
    l2_norm = np.linalg.norm(g)

    return np.where(l2_norm > max_norm, np.dot(g, max_norm/l2_norm), g)
    