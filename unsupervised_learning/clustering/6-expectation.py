#!/usr/bin/env python3
"""Module for the expectation step of a GMM."""

import numpy as np

pdf = __import__('5-pdf').pdf


def expectation(X, pi, m, S):
    """
    Calculates the expectation step in the EM algorithm.

    X has shape (n, d).
    pi has shape (k,).
    m has shape (k, d).
    S has shape (k, d, d).

    Returns:
        g: Posterior probabilities with shape (k, n).
        log_likelihood: Total log likelihood.
        None, None on failure.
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
            or S.shape != (k, d, d)):
        return None, None

    g = np.zeros((k, n))

    for i in range(k):
        P = pdf(X, m[i], S[i])

        if P is None:
            return None, None

        g[i] = pi[i] * P

    likelihood = np.sum(g, axis=0)

    if np.any(likelihood <= 0):
        return None, None

    log_likelihood = np.sum(np.log(likelihood))

    g = g / likelihood

    return g, log_likelihood
