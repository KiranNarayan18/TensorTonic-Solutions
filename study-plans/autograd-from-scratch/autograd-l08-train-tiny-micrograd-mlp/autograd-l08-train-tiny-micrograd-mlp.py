
import torch

def train_tiny_micrograd_mlp(
    inputs: torch.Tensor,
    targets: torch.Tensor,
    weights: list[torch.Tensor],
    biases: list[torch.Tensor],
    learning_rate: float,
    steps: int
) -> tuple:

    # Clone parameters to preserve original inputs
    weights = [w.clone() for w in weights]
    biases = [b.clone() for b in biases]
    targets = targets.reshape(-1, 1)

    loss_history = []

    # Forward propagation helper
    def forward(x):
        activations = [x]

        for w, b in zip(weights, biases):
            a = torch.tanh(activations[-1] @ w.T + b)
            activations.append(a)

        return activations

    # Training
    for _ in range(steps):

        activations = forward(inputs)
        predictions = activations[-1]

        # Sum of squared errors
        loss = torch.sum((predictions - targets) ** 2)

        # Store zero-dimensional tensor before update
        loss_history.append(loss.clone())

        # Empty batch: no parameter updates
        if inputs.shape[0] == 0:
            continue

        # Backpropagation
        delta = 2 * (predictions - targets)
        delta = delta * (1 - predictions ** 2)

        grad_weights = [None] * len(weights)
        grad_biases = [None] * len(biases)

        for layer in reversed(range(len(weights))):

            grad_weights[layer] = delta.T @ activations[layer]
            grad_biases[layer] = delta.sum(dim=0)

            if layer > 0:
                delta = delta @ weights[layer]
                delta = delta * (1 - activations[layer] ** 2)

        # Gradient descent update
        with torch.no_grad():
            for i in range(len(weights)):
                weights[i] -= learning_rate * grad_weights[i]
                biases[i] -= learning_rate * grad_biases[i]

    # Final predictions using trained parameters
    with torch.no_grad():
        activations = forward(inputs)
        final_predictions = activations[-1].reshape(-1)

        final_loss = torch.sum(
            (activations[-1] - targets) ** 2
        )

    return (
        final_predictions,
        final_loss,
        weights,
        biases,
        loss_history
    )
