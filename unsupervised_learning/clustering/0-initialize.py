#!/usr/bin/env python3
"""Module for initializing K-means cluster centroids."""

import numpy as np


def initialize(X, k):
    """
    Initialize centroids for K-means clustering.

    X is a numpy.ndarray of shape (n, d) containing the dataset.
    k is a positive integer representing the number of clusters.

    The centroids are initialized using a multivariate uniform
    distribution between the minimum and maximum values of X
    along each dimension.

    Returns:
        numpy.ndarray: Initialized centroids of shape (k, d),
        or None if X or k is invalid.
    """
    # Validate the dataset and number of clusters
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None
    if not isinstance(k, int) or k <= 0:
        return None

    # Find the minimum and maximum values along each dimension
    min_vals = np.min(X, axis=0)
    max_vals = np.max(X, axis=0)

    # Generate k random centroids within the data range
    centroids = np.random.uniform(
        min_vals,
        max_vals,
        size=(k, X.shape[1])
    )

    return centroids
