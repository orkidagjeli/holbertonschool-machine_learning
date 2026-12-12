#!/usr/bin/env python3
"""Module for initializing Gaussian Mixture Model variables."""

import numpy as np

kmeans = __import__('1-kmeans').kmeans


def initialize(X, k):
    """
    Initialize the variables for a Gaussian Mixture Model.

    X is a numpy.ndarray of shape (n, d) containing the dataset.
    k is a positive integer representing the number of clusters.

    Returns:
        pi: Priors of shape (k,), initialized evenly.
        m: Means of shape (k, d), initialized with K-means.
        S: Covariance matrices of shape (k, d, d), initialized
           as identity matrices.
        Returns None, None, None if initialization fails.
    """
    if (not isinstance(X, np.ndarray) or X.ndim != 2
            or X.shape[0] == 0 or X.shape[1] == 0
            or not isinstance(k, int) or k <= 0
            or k > X.shape[0]):
        return None, None, None

    # Initialize the means using K-means
    m, clss = kmeans(X, k)

    if m is None or clss is None:
        return None, None, None

    # Initialize equal priors
    pi = np.full(k, 1 / k)

    # Initialize covariance matrices as identity matrices
    S = np.tile(np.identity(X.shape[1]), (k, 1, 1))

    return pi, m, S
