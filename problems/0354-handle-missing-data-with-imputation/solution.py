import numpy as np

def impute_missing_data(data: np.ndarray, strategy: str = 'mean') -> np.ndarray:
    data = np.array(data, dtype=float)

    for j in range(data.shape[1]):
        valid = data[~np.isnan(data[:,j]),j]

        if len(valid) == 0:
            continue

        if strategy == "mean":
            value = np.mean(valid)
        elif strategy == "median":
            value = np.median(valid)
        elif strategy == "mode":
            uniquie, counts = np.unique(valid, return_counts=True)
            value = uniquie[np.argmax(counts)]
        data[np.isnan(data[:,j]),j]=value

    return data