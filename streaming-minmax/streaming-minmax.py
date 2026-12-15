import numpy as np

def streaming_minmax(D: int, batches: list, eps: float = 1e-8) -> dict:
    """
    Returns a dictionary with normalized_batches, min, and max.
    """
    # Write code here
    g_min = np.full(D, np.inf)
    g_max = np.full(D, -np.inf)
    batches_norm = []
    

    for batch in batches:
        batch = np.asarray(batch)

        g_min = np.minimum(g_min, np.min(batch, axis=0))
        g_max = np.maximum(g_max, np.max(batch, axis=0))


        normalized = (batch - g_min) / (g_max - g_min + eps)

        batches_norm.append(normalized)

    return {"normalized_batches": batches_norm, "min": g_min, "max": g_max}
