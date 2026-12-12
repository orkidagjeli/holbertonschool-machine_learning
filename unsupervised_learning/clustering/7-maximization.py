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
        None, None, None on failure.
    """
    if (not isinstance(X, np.ndarray) or X.ndim != 2
            or not isinstance(g, np.ndarray) or g.ndim != 2):
        return None, None, None

    n, d = X.shape
    k = g.shape[0]

    if (n == 0 or d == 0 or k == 0
            or g.shape[1] != n):
        return None, None, None

    if (not np.issubdtype(X.dtype, np.number)
            or not np.issubdtype(g.dtype, np.number)):
        return None, None, None

    if (not np.all(np.isfinite(X))
            or not np.all(np.isfinite(g))):
        return None, None, None

    nk = np.sum(g, axis=1)

    if np.any(nk == 0):
        return None, None, None

    pi = nk / n
    m = np.dot(g, X) / nk[:, np.newaxis]

    S = np.zeros((k, d, d))

    for i in range(k):
        diff = X - m[i]
        weighted_diff = g[i, :, np.newaxis] * diff
        S[i] = np.dot(weighted_diff.T, diff) / nk[i]

    return pi, m, S
