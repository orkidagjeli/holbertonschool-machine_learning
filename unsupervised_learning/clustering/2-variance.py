#!/usr/bin/env python3
"""Module for calculating total intra-cluster variance."""

import numpy as np


def variance(X, C):
    """
    Calculate the total intra-cluster variance of a dataset.

    X is a numpy.ndarray of shape (n, d) containing the data.
    C is a numpy.ndarray of shape (k, d) containing centroids.

    The variance is calculated by finding the squared Euclidean
    distance between each data point and its nearest centroid,
    then summing all the minimum distances.

    Returns:
        float: Total intra-cluster variance, or None on failure.
    """
    # Validate the input arrays
    if (not isinstance(X, np.ndarray) or X.ndim != 2
            or not isinstance(C, np.ndarray) or C.ndim != 2
            or X.shape[1] != C.shape[1]
            or C.shape[0] == 0):
        return None

    # Calculate the squared Euclidean distances
    distances = np.sum(
        (X[:, np.newaxis, :] - C[np.newaxis, :, :]) ** 2,
        axis=2
    )

    # Find the minimum squared distance for each data point
    min_distances = np.min(distances, axis=1)

    # Sum all minimum distances to get total variance
    var = np.sum(min_distances)

    return var
