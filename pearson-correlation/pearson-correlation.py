import numpy as np

def pearson_correlation(X: list) -> np.ndarray:
    X = np.asarray(X, dtype=float)

    means = np.mean(X, axis=0)
    deviations = X - means

    numerator = deviations.T @ deviations

    denominator = np.sqrt(
        np.sum(deviations ** 2, axis=0)
    )

    corr_matrix = numerator / np.outer(denominator, denominator)

    return corr_matrix

