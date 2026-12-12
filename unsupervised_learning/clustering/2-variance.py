#!/usr/bin/env python3
"""Module that calculates intra-cluster variance."""

import numpy as np


def variance(X, C):
    """Calculate the total intra-cluster variance.

    X is a numpy.ndarray of shape (n, d).
    C is a numpy.ndarray of shape (k, d).

    Returns the total variance, or None on failure.
    """
    # Validate the input arrays
    if (not isinstance(X, np.ndarray) or X.ndim != 2
            or not isinstance(C, np.ndarray) or C.ndim != 2
            or X.shape[1] != C.shape[1]
            or C.shape[0] == 0):
        return None

    # Calculate squared Euclidean distances
    distances = np.sum(
        (X[:, np.newaxis, :] - C[np.newaxis, :, :]) ** 2,
        axis=2
    )

    # Get the minimum squared distances
    min_distances = np.min(distances, axis=1)

    # Calculate total variance
    var = np.sum(min_distances)

    return var
