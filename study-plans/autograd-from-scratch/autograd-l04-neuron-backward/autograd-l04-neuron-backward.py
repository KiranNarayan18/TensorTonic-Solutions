import torch

def neuron_backward(inputs: torch.Tensor, weights: torch.Tensor, bias: torch.Tensor, upstream_gradient: torch.Tensor) -> tuple:
    """
    Returns a tuple of tensors: output, input gradients, weight gradients, bias gradient.
    """
    
    # inputs = torch.as_tensor(inputs, dtype=torch.float64)
    # weights = torch.as_tensor(weights, dtype=torch.float64)
    # bias = torch.as_tensor(bias, dtype=torch.float64)
    # upstream_gradient = torch.as_tensor(upstream_gradient, dtype=torch.float64)

    # print(inputs, inputs.shape[0])
    # print(weights)
    # print(bias)
    # print(upstream_gradient)

    z = torch.dot(inputs, weights) + bias
    y_pred = torch.tanh(z)
    # print(type(y_pred))
    
    dz = upstream_gradient * (1 - y_pred**2)
    input_gradients = dz * inputs
    weight_gradients = dz * weights
    
    return (y_pred, weight_gradients, input_gradients, dz)
