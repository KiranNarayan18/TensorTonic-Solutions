import numpy as np

def leaky_relu(x: list | float, alpha: float = 0.01) -> np.ndarray:
    """
    Returns elementwise Leaky ReLU values as a NumPy array matching the input shape.
    """
    # Write code here
    return np.maximum(np.multiply(alpha,x),x)
    
    a = np.asarray(x, dtype=float)
    return np.where(a>=0, a, alpha*a)
    