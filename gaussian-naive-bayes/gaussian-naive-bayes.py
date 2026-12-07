import math
import numpy as np

def gaussian_naive_bayes(X_train: list, y_train: list, X_test: list) -> list:
    """
    Returns a predicted class label for every test sample.
    """

    X_train = np.asarray(X_train)
    y_train = np.asarray(y_train)
    X_test = np.asarray(X_test)

    classes = np.unique(y_train)
    total_samples = len(y_train)

    priors = dict()
    for c in classes:
        class_count = (y_train == c).sum()
        priors[c] = class_count / total_samples


    means = dict()
    variances = dict()
    for c in classes:
        filtered_data = X_train[y_train == c]
        means[c] = np.mean(filtered_data, axis=0)
        variances[c] = np.var(filtered_data, axis=0)

    
    predictions = []
    for sample in X_test:
        posterior = {}
        for c in classes:
            probability = math.log(priors[c])

            for i in range(len(sample)):
                mean = means[c][i]
                variance = variances[c][i] + 1e-9

                x = sample[i]
                log_likelihood = (-0.5 * math.log(2 * math.pi * variance) - ((x - mean) ** 2) / (2 * variance))

                probability += log_likelihood
            
            posterior[c] = probability
        
        predicted_class = max(
            posterior,
            key=posterior.get
        )

        predictions.append(predicted_class)

    return np.asarray(predictions)