import math
import numpy as np

def gaussian_kernel(size: int, sigma: float) -> list:
    """
    Returns a square two-dimensional list.
    """
    # Write code here
    center = size // 2

    d = 2 * sigma * sigma
    g_list = []
    t = 0
    for i in range(size):
        x = i-center
        row = []
        for j in range(size):
            y = j-center

            g = math.exp(-(x**2+y**2) / d)
            # g = g / (d * math.pi)
            t += g
            row.append(g)

        g_list.append(row)

    # g = np.asarray(g_list)

    return [[weight / t for weight in row] for row in g_list]