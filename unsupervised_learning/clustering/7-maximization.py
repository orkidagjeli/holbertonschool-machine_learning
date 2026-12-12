#!/usr/bin/env python3
"""Maximization step of the EM algorithm for a GMM"""
import numpy as np


def maximization(X, g):
    """
    Calculates the maximization step in the EM algorithm for a GMM.

    X: numpy.ndarray of shape (n, d), the data set
    g: numpy.ndarray of shape (k, n), posterior probabilities of each
       data point for each cluster

    Returns: pi, m, S, or None, None, None on failure
        pi: numpy.ndarray of shape (k,), updated priors
        m: numpy.ndarray of shape (k, d), updated centroid means
        S: numpy.ndarray of shape (k, d, d), updated covariance matrices
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None, None, None
    if not isinstance(g, np.ndarray) or g.ndim != 2:
        return None, None, None

    n, d = X.shape
    k = g.shape[0]
    if g.shape[1] != n:
        return None, None, None

    # Each data point's posteriors must sum to 1 across the clusters
    if not np.isclose(g.sum(axis=0), 1).all():
        return None, None, None

    # Effective number of points per cluster, shape (k,)
    Nk = g.sum(axis=1)
    if np.any(Nk == 0):
        return None, None, None

    # Updated priors, shape (k,)
    pi = Nk / n

    # Updated means, shape (k, d): weighted average of the data
    m = (g @ X) / Nk[:, np.newaxis]

    # Updated covariances, shape (k, d, d): the only loop, over clusters
    S = np.zeros((k, d, d))
    for i in range(k):
        diff = X - m[i]                                   # (n, d)
        S[i] = (g[i][:, np.newaxis] * diff).T @ diff / Nk[i]

    return pi, m, S
