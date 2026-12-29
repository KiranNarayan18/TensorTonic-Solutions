import numpy as np

def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as matrix.
    """
    # Write code here
    ord_val = {"l1": 1, "l2": 2, "max": np.inf}
    matrix = np.asarray(matrix, dtype=float)
    norms = np.linalg.vector_norm(matrix, ord=ord_val[norm_type], axis=axis,  keepdims=True)

    result = np.divide(matrix, norms, out=np.zeros_like(matrix, dtype=float), where=norms != 0 )

    return result