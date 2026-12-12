#!/usr/bin/env python3
"""Module for the expectation step of the GMM algorithm."""

import numpy as np

pdf = __import__('5-pdf').pdf


def expectation(X, pi, m, S):
    """
    Calculate the expectation step in the EM algorithm.

    X is a numpy.ndarray of shape (n, d).
    pi is a numpy.ndarray of shape (k,).
    m is a numpy.ndarray of shape (k, d).
    S is a numpy.ndarray of shape (k, d, d).

    Returns:
        g: Posterior probabilities of shape (k, n).
        log_likelihood: Total log likelihood.
        Returns None, None on failure.
    """
    if (not isinstance(X, np.ndarray) or X.ndim != 2
            or not isinstance(pi, np.ndarray) or pi.ndim != 1
            or not isinstance(m, np.ndarray) or m.ndim != 2
            or not isinstance(S, np.ndarray) or S.ndim != 3):
        return None, None

    n, d = X.shape
    k = pi.shape[0]

    if (n == 0 or d == 0 or k == 0
            or m.shape != (k, d)
            or S.shape != (k, d, d)
            or np.any(pi <= 0)
            or not np.all(np.isfinite(pi))
            or not np.all(np.isfinite(X))
            or not np.all(np.isfinite(m))
            or not np.all(np.isfinite(S))):
        return None, None

    # Calculate the weighted PDF for each cluster
    g = np.zeros((k, n))

    for i in range(k):
        P = pdf(X, m[i], S[i])

        if P is None:
            return None, None

        g[i] = pi[i] * P

    # Calculate the total probability for each data point
    likelihood = np.sum(g, axis=0)

    if np.any(likelihood <= 0) or not np.all(np.isfinite(likelihood)):
        return None, None

    # Normalize posterior probabilities
    g = g / likelihood

    # Calculate the total log likelihood
    log_likelihood = np.sum(np.log(likelihood))

    return g, log_likelihood
