#!/usr/bin/env python3
"""Finds the best number of clusters for a GMM using BIC"""
import numpy as np
expectation_maximization = __import__('8-EM').expectation_maximization


def BIC(X, kmin=1, kmax=None, iterations=1000, tol=1e-5, verbose=False):
    """
    Finds the best number of clusters for a GMM using the Bayesian
    Information Criterion.

    X: numpy.ndarray of shape (n, d), the data set
    kmin: positive integer, minimum number of clusters (inclusive)
    kmax: positive integer, maximum number of clusters (inclusive);
          if None, the maximum possible (the number of data points)
    iterations: positive integer, maximum iterations for the EM algorithm
    tol: non-negative float, tolerance for the EM algorithm
    verbose: bool, whether the EM algorithm prints information

    Returns: best_k, best_result, l, b, or None, None, None, None on failure
        best_k: best value for k based on its BIC
        best_result: tuple (pi, m, S) for the best number of clusters
        l: numpy.ndarray of shape (kmax - kmin + 1,), log likelihood
           for each cluster size tested
        b: numpy.ndarray of shape (kmax - kmin + 1,), BIC value for each
           cluster size tested, where BIC = p * ln(n) - 2 * log likelihood
    """
    fail = (None, None, None, None)
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return fail
    n, d = X.shape
    if not isinstance(kmin, int) or isinstance(kmin, bool) or kmin <= 0:
        return fail
    if kmax is None:
        kmax = n
    if not isinstance(kmax, int) or isinstance(kmax, bool) or kmax <= kmin:
        return fail
    if kmax > n:
        return fail
    if (not isinstance(iterations, int) or isinstance(iterations, bool)
            or iterations <= 0):
        return fail
    if (not isinstance(tol, (int, float)) or isinstance(tol, bool)
            or tol < 0):
        return fail
    if not isinstance(verbose, bool):
        return fail

    size = kmax - kmin + 1
    log_likes = np.zeros(size)
    bics = np.zeros(size)
    best_k = None
    best_result = None
    best_bic = np.inf

    for idx, k in enumerate(range(kmin, kmax + 1)):
        pi, m, S, _, log_like = expectation_maximization(
            X, k, iterations, tol, verbose)
        if pi is None:
            return fail
        # free parameters: k priors minus 1 (they sum to 1), k means of
        # size d, and k symmetric covariance matrices of d(d + 1) / 2 each
        p = (k - 1) + k * d + k * d * (d + 1) / 2
        bic = p * np.log(n) - 2 * log_like
        log_likes[idx] = log_like
        bics[idx] = bic
        if bic < best_bic:
            best_bic = bic
            best_k = k
            best_result = (pi, m, S)

    return best_k, best_result, log_likes, bics
