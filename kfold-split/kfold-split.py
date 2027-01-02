import numpy as np

def kfold_split(N: int, k: int, shuffle: bool = True, seed: int = 0) -> list:
    """
    Returns a list of dictionaries with train_idx and val_idx.
    """
    # Write code here
    rng = np.random.default_rng(seed)

    indices = rng.permutation(N) if shuffle else np.arange(N)

    # fold_sizes = np.full(k, N//k, dtype=int)
    # fold_sizes[:N%k] += 1

    # folds = []
    # start = 0
    # for size in fold_sizes:
    #     folds.append(indices[start:start + size])
    #     start += size
    
    folds = np.array_split(indices, k)
    
    result = []
    for i in range(k):
        valid_idx = folds[i]

        train_idx = np.concatenate([folds[j] for j in range(k) if j != i ])

        result.append({"train_idx": train_idx, "val_idx": valid_idx})


    return result

        




        