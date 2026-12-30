import numpy as np

def calculate_eigenvalues(matrix: list) -> np.ndarray:
    """
    Returns a sorted NumPy array of real eigenvalues.
    """
    # Write code here
    matrix = np.asarray(matrix, dtype=np.float64)
    eigen_values, _ = np.linalg.eig(matrix)

    return np.sort(eigen_values)