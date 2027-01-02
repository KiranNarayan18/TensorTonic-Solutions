# TensorTonic Solutions

Welcome to my TensorTonic solutions repository!

Here you'll find my solutions to various machine learning and deep learning problems from [TensorTonic](https://tensortonic.com).

## What is TensorTonic?

TensorTonic is a platform where you can implement core algorithms of Machine Learning from scratch.

This repository contains my personal solutions to these problems, automatically synchronized from the platform.

<!-- tensortonic:start -->
# Kiran N's TensorTonic Solutions

Verified machine learning implementations completed on [TensorTonic](https://www.tensortonic.com/?utm_source=github&utm_medium=community&utm_campaign=solutions).

<p align="center">
  <img src="https://www.tensortonic.com/api/badge/kiran_work45.svg" alt="TensorTonic Verified Solutions" width="100%" />
</p>

| Problem | Description |
|---|---|
| [Implement AdaDelta Update Step](https://www.tensortonic.com/problems/adadelta-optimizer?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement a vectorized AdaDelta update in NumPy using running gradient and parameter-update averages without a manual learning rate. |
| [AdaGrad Optimizer](https://www.tensortonic.com/problems/adagrad-optimizer?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement a vectorized AdaGrad update in NumPy with accumulated squared gradients and adaptive per-parameter learning rates. |
| [Implement Adam Optimizer Step](https://www.tensortonic.com/problems/adam-optimizer?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement one vectorized Adam optimizer step in NumPy with first and second moments, bias correction, and elementwise parameter updates. |
| [Anchor Box Generation](https://www.tensortonic.com/problems/anchor-box-generation?utm_source=github&utm_medium=community&utm_campaign=solutions) | Generate object-detection anchor boxes across a feature grid for every scale and aspect-ratio combination. |
| [Backpropagate Through a Scalar Neuron](https://www.tensortonic.com/problems/autograd-l04-neuron-backward?utm_source=github&utm_medium=community&utm_campaign=solutions) | Evaluate one tanh neuron and manually propagate an upstream gradient to its inputs, weights, and bias. |
| [Evaluate a Scalar Neuron](https://www.tensortonic.com/problems/autograd-l04-neuron-forward?utm_source=github&utm_medium=community&utm_campaign=solutions) | Evaluate a scalar PyTorch tanh neuron from aligned inputs, weights, and bias using promoted floating-point types. |
| [Evaluate a Dense Layer](https://www.tensortonic.com/problems/autograd-l07-dense-layer-forward?utm_source=github&utm_medium=community&utm_campaign=solutions) | Evaluate a PyTorch layer of independent scalar neurons sharing one input vector, with optional elementwise tanh. |
| [Choose a Neuron’s Activation](https://www.tensortonic.com/problems/autograd-l07-scalar-neuron-module?utm_source=github&utm_medium=community&utm_campaign=solutions) | Evaluate a supplied scalar PyTorch neuron in linear or tanh mode while preserving the input dtype and device. |
| [Train a Tiny Micrograd MLP](https://www.tensortonic.com/problems/autograd-l08-train-tiny-micrograd-mlp?utm_source=github&utm_medium=community&utm_campaign=solutions) | Train a supplied scalar-output MLP with manual reverse-mode differentiation and deterministic gradient descent. |
| [Bernoulli Probability Mass Function & Moments](https://www.tensortonic.com/problems/bernoulli-pmf?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute the Bernoulli probability mass function, expected value, and variance for a valid success probability. |
| [Implement BM25 Ranking Score](https://www.tensortonic.com/problems/bm25?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement BM25 document ranking with term frequency saturation, inverse document frequency, and length normalization. |
| [Bootstrap Mean & Confidence Interval](https://www.tensortonic.com/problems/bootstrap-mean?utm_source=github&utm_medium=community&utm_campaign=solutions) | Estimate a sample mean and confidence interval through reproducible bootstrap resampling of numeric observations. |
| [Implement Cosine Similarity](https://www.tensortonic.com/problems/cosine-similarity?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement cosine similarity from scratch with NumPy. Covers dot products, Euclidean norms and zero-vector handling, with tests in the browser. |
| [Train a Deterministic BPE Vocabulary](https://www.tensortonic.com/problems/cs336-l01-train-byte-pair-encoding?utm_source=github&utm_medium=community&utm_campaign=solutions) | Choose the highest count with a lexicographic byte-string tie break, assign the next token ID, and replace non-overlapping matches from left to right. |
| [Canonicalize Pairwise Preference Data](https://www.tensortonic.com/problems/cs336-l15-canonical-preference-pairs?utm_source=github&utm_medium=community&utm_campaign=solutions) | Convert complete strict candidate rankings into deterministic winner-loser pairs and reject invalid prompt records. |
| [Implement Dot Product](https://www.tensortonic.com/problems/dot-product?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement the dot product of equal-length numeric vectors by summing element-wise products without library shortcuts. |
| [Implement Dropout (Training Mode)](https://www.tensortonic.com/problems/dropout-training?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement training-mode dropout in NumPy with random masking and inverted scaling of retained activations. |
| [Calculate Eigenvalues of a Matrix](https://www.tensortonic.com/problems/eigenvalues?utm_source=github&utm_medium=community&utm_campaign=solutions) | Calculate the eigenvalues of a square matrix and return them in the format required by the numerical contract. |
| [ELU Activation](https://www.tensortonic.com/problems/elu-activation?utm_source=github&utm_medium=community&utm_campaign=solutions) | Apply the ELU activation element-wise, retaining positive inputs and exponentially transforming negative values. |
| [Compute Entropy for a Node](https://www.tensortonic.com/problems/entropy-node?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute decision-tree node entropy from class labels using empirical class probabilities and base-two logarithms. |
| [Expected Value (Discrete Distribution)](https://www.tensortonic.com/problems/expected-value-discrete?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute the expected value of a discrete distribution from matched outcomes and normalized probabilities. |
| [Gaussian Blur Kernel](https://www.tensortonic.com/problems/gaussian-blur-kernel?utm_source=github&utm_medium=community&utm_campaign=solutions) | Generate a normalized 2D Gaussian blur kernel from an odd kernel size and positive standard deviation. |
| [Gaussian Naive Bayes](https://www.tensortonic.com/problems/gaussian-naive-bayes?utm_source=github&utm_medium=community&utm_campaign=solutions) | Fit Gaussian Naive Bayes class statistics and predict labels from priors and feature likelihoods. |
| [Gradient Clipping (Global Norm)](https://www.tensortonic.com/problems/gradient-clipping?utm_source=github&utm_medium=community&utm_campaign=solutions) | Clip a NumPy gradient array by its global L2 norm while preserving direction when scaling is required. |
| [Implement Gradient Descent for a 1D Quadratic](https://www.tensortonic.com/problems/gradient-descent-quadratic?utm_source=github&utm_medium=community&utm_campaign=solutions) | Optimize a one-dimensional quadratic with iterative gradient descent and return the parameter trajectory. |
| [Impute Missing Values (mean/median)](https://www.tensortonic.com/problems/impute-missing?utm_source=github&utm_medium=community&utm_campaign=solutions) | Impute missing numeric values column-wise with either the mean or median while leaving observed values unchanged. |
| [K-Fold Split (Indices Only)](https://www.tensortonic.com/problems/kfold-split?utm_source=github&utm_medium=community&utm_campaign=solutions) | Generate deterministic K-fold train and validation index splits that use every sample exactly once for validation. |
| [Implement Leaky ReLU (with α)](https://www.tensortonic.com/problems/leaky-relu?utm_source=github&utm_medium=community&utm_campaign=solutions) | Apply Leaky ReLU element-wise with a configurable negative slope while retaining positive inputs. |
| [Linear Layer Forward](https://www.tensortonic.com/problems/linear-layer-forward?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement a dense linear layer forward pass by multiplying inputs by weights and adding a bias vector. |
| [Logistic Regression Training Loop](https://www.tensortonic.com/problems/logistic-regression-training?utm_source=github&utm_medium=community&utm_campaign=solutions) | Train binary logistic regression in NumPy using sigmoid probabilities, gradient descent, and learned weight and bias parameters. |
| [Implement Matrix Normalization](https://www.tensortonic.com/problems/matrix-normalization?utm_source=github&utm_medium=community&utm_campaign=solutions) | Normalize a NumPy matrix using the specified axis and norm while safely handling zero-magnitude slices. |
| [Matrix Transpose](https://www.tensortonic.com/problems/matrix-transpose?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement matrix transpose in NumPy without built-in transpose helpers, preserving rectangular shapes and the original input. |
| [Mean, Median, Mode](https://www.tensortonic.com/problems/mean-median-mode?utm_source=github&utm_medium=community&utm_campaign=solutions) | Calculate the mean, median, and deterministic mode of a numeric collection, including tied frequencies. |
| [Mean Rating Imputation](https://www.tensortonic.com/problems/mean-rating-imputation?utm_source=github&utm_medium=community&utm_campaign=solutions) | Fill missing user-item ratings with the required row or column mean while preserving observed ratings. |
| [Min-Max Scaling](https://www.tensortonic.com/problems/min-max-scaling?utm_source=github&utm_medium=community&utm_campaign=solutions) | Scale numeric values to a requested range using observed minimum and maximum values with constant-input handling. |
| [Pad Sequences](https://www.tensortonic.com/problems/pad-sequences?utm_source=github&utm_medium=community&utm_campaign=solutions) | Pad or truncate variable-length token ID sequences in NumPy with configurable maximum length and padding values. |
| [Compute Pearson Correlation Matrix](https://www.tensortonic.com/problems/pearson-correlation?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute the Pearson correlation matrix between numeric features using centered covariance and standard deviations. |
| [Percent Change](https://www.tensortonic.com/problems/percent-change?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute period-over-period percentage changes in a numeric time series with defined initial-value handling. |
| [Implement Positional Encoding (sin/cos)](https://www.tensortonic.com/problems/positional-encoding?utm_source=github&utm_medium=community&utm_campaign=solutions) | Generate sinusoidal Transformer positional encodings across sequence positions and embedding dimensions, with the formula and tests in the browser. |
| [Precision and Recall at K](https://www.tensortonic.com/problems/precision-recall-at-k?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute precision@K and recall@K for recommendation systems by comparing ranked predictions with relevant items, with tests in the browser. |
| [ReLU](https://www.tensortonic.com/problems/relu?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement ReLU activation in CUDA with one thread per element, bounds checks, and branch-efficient rectification. |
| [Implement ReLU Activation](https://www.tensortonic.com/problems/relu-activation?utm_source=github&utm_medium=community&utm_campaign=solutions) | Apply the ReLU activation element-wise by replacing negative values with zero and preserving nonnegative inputs. |
| [Remove Stopwords](https://www.tensortonic.com/problems/remove-stopwords?utm_source=github&utm_medium=community&utm_campaign=solutions) | Remove tokens found in a supplied stopword collection while preserving the order of remaining words. |
| [RMSProp Optimizer (Single Update Step)](https://www.tensortonic.com/problems/rmsprop-optimizer?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement one RMSProp update in NumPy using an exponential squared-gradient average and adaptive scaling. |
| [Robust Scaling](https://www.tensortonic.com/problems/robust-scaling?utm_source=github&utm_medium=community&utm_campaign=solutions) | Scale numeric features with the median and interquartile range, robust to outliers, with constant-spread handling and tests in the browser. |
| [Sample Variance & Standard Deviation](https://www.tensortonic.com/problems/sample-var-std?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute sample variance and standard deviation with Bessel's correction from a numeric collection. |
| [Implement Sigmoid in NumPy](https://www.tensortonic.com/problems/sigmoid-numpy?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement a vectorized sigmoid activation in NumPy for scalars, lists, vectors, and matrices, including large positive and negative inputs. |
| [Streaming Min-Max Normalization](https://www.tensortonic.com/problems/streaming-minmax?utm_source=github&utm_medium=community&utm_campaign=solutions) | Update per-feature running minima and maxima, then normalize each incoming numeric batch with the new state. |
| [Swish](https://www.tensortonic.com/problems/swish?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement fused Swish or SiLU activation in CUDA with one thread per element and device exponential math. |
| [Implement Tanh Activation](https://www.tensortonic.com/problems/tanh-activation?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement the hyperbolic tangent activation element-wise with outputs bounded between minus one and one. |
| [Implement z-Score Standardization](https://www.tensortonic.com/problems/zscore-standardization?utm_source=github&utm_medium=community&utm_campaign=solutions) | Standardize NumPy features to zero mean and unit variance with explicit handling for constant columns. |

View my verified ML profile: [TensorTonic profile](https://www.tensortonic.com/profile/kiran_work45?utm_source=github&utm_medium=community&utm_campaign=solutions)
<!-- tensortonic:end -->
