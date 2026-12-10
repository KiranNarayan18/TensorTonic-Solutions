import numpy as np

def adadelta_step(w: list, grad: list, E_grad_sq: list, E_update_sq: list, rho: float = 0.9, eps: float = 1e-6) -> dict:
    """
    Returns a dictionary with new_w, new_E_grad_sq, and new_E_update_sq.
    """
    w = np.asarray(w, dtype=float)
    grad = np.asarray(grad, dtype=float)
    E_grad_sq = np.asarray(E_grad_sq, dtype=float)  ## t-1
    E_update_sq = np.asarray(E_update_sq, dtype=float) ## t-1

    gradient_sq = rho * E_grad_sq + (1.0 - rho) * (grad ** 2) ## t

    n = np.sqrt(E_update_sq + eps)
    d = np.sqrt(gradient_sq + eps)

    delta_w = -(n / d) * grad

    new_w = w + delta_w

    update_sq = rho * E_update_sq + (1-rho) * (delta_w**2)

    return {"new_w": new_w, "new_E_grad_sq": gradient_sq, "new_E_update_sq": update_sq}  