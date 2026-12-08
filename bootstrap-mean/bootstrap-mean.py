import numpy as np

def bootstrap_mean(x: list, n_bootstrap: int = 1000, ci: float = 0.95, seed: int = 0) -> dict:
    """
    Returns a dictionary with bootstrap_mean, lower, and upper.
    """
    # Write code here
    x = np.asarray(x, dtype=float)
    rng = np.random.default_rng(seed)

    N = len(x)
    means = []

    for b in range(n_bootstrap):
        random_elements = rng.choice(x, size=N, replace=True)
        # print('random_elements', random_elements)
        means.append(np.mean(random_elements))
        # print('means', means)
   
    alpha = (1 - ci) / 2

    lower = np.quantile(means, alpha)
    upper = np.quantile(means, 1-alpha)

    return {"bootstrap_mean": np.mean(means), "lower": lower, "upper": upper}


