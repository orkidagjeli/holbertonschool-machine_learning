#!/usr/bin/env python3
"""Module for the maximization step of a GMM."""

import numpy as np


def maximization(X, g):
    """
    Calculate the maximization step in the EM algorithm.

    X is a numpy.ndarray of shape (n, d).
    g is a numpy.ndarray of shape (k, n).

    Returns:
        pi: Updated priors of shape (k,).
        m: Updated means of shape (k, d).
        S: Updated covariance matrices of shape (k, d, d).
        Returns None, None, None on failure.
    """
    if (not isinstance(X, np.ndarray) or X.ndim != 2
            or not isinstance(g, np.ndarray) or g.ndim != 2):
        return None, None, None

    n, d = X.shape
    k = g.shape[0]

    if (n == 0 or d == 0 or k == 0
            or g.shape[1] != n
            or not np.all(np.isfinite(X))
            or not np.all(np.isfinite(g))
            or np.any(g < 0)):
        return None, None, None

    # Calculate the total probability assigned to each cluster
    nk = np.sum(g, axis=1)

    if np.any(nk <= 0):
        return None, None, None

    # Calculate the updated priors
    pi = nk / n

    # Calculate the updated means
    m = np.dot(g, X) / nk[:, np.newaxis]

    # Initialize covariance matrices
    S = np.zeros((k, d, d))

    # Calculate the covariance matrix of each cluster
    for i in range(k):
        diff = X - m[i]
        weighted_diff = g[i, :, np.newaxis] * diff
        S[i] = np.dot(weighted_diff.T, diff) / nk[i]

    return pi, m, S
