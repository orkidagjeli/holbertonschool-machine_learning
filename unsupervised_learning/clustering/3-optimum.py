#!/usr/bin/env python3
"""Module for finding the optimum number of K-means clusters."""

import numpy as np

kmeans = __import__('1-kmeans').kmeans
variance = __import__('2-variance').variance


def optimum_k(X, kmin=1, kmax=None, iterations=1000):
    """
    Analyze different cluster sizes to find the optimum k.

    X is a numpy.ndarray of shape (n, d).
    kmin is the minimum number of clusters.
    kmax is the maximum number of clusters.
    iterations is the maximum number of K-means iterations.

    Returns:
        results: List of K-means results for each cluster size.
        d_vars: List of variance differences from the first cluster size.
        Returns None, None on failure.
    """
    # Validate the input
    if (not isinstance(X, np.ndarray) or X.ndim != 2
            or X.shape[0] == 0 or X.shape[1] == 0
            or not isinstance(kmin, int) or kmin <= 0
            or not isinstance(iterations, int) or iterations <= 0):
        return None, None

    # Set the maximum number of clusters
    if kmax is None:
        kmax = X.shape[0]

    if (not isinstance(kmax, int) or kmax <= kmin
            or kmax > X.shape[0]):
        return None, None

    # Initialize result lists
    results = []
    variances = []

    # Test each cluster size
    for k in range(kmin, kmax + 1):
        C, clss = kmeans(X, k, iterations)

        if C is None or clss is None:
            return None, None

        # Calculate the total intra-cluster variance
        var = variance(X, C)

        if var is None:
            return None, None

        results.append((C, clss))
        variances.append(var)

    # Calculate variance differences from the first variance
    d_vars = [variances[0] - var for var in variances]

    return results, d_vars
