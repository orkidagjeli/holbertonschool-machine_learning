#!/usr/bin/env python3
"""Expectation maximization for a GMM"""
import numpy as np
initialize = __import__('4-initialize').initialize
expectation = __import__('6-expectation').expectation
maximization = __import__('7-maximization').maximization


def expectation_maximization(X, k, iterations=1000, tol=1e-5, verbose=False):
    """
    Performs the expectation maximization for a GMM.

    X: numpy.ndarray of shape (n, d), the data set
    k: positive integer, number of clusters
    iterations: positive integer, maximum number of iterations
    tol: non-negative float, stop early if the change in log likelihood
         is less than or equal to tol
    verbose: bool, if True print the log likelihood after 0 iterations,
             every 10 iterations and after the last iteration

    Returns: pi, m, S, g, l, or None, None, None, None, None on failure
        pi: numpy.ndarray of shape (k,), priors for each cluster
        m: numpy.ndarray of shape (k, d), centroid means
        S: numpy.ndarray of shape (k, d, d), covariance matrices
        g: numpy.ndarray of shape (k, n), posterior probabilities
        l: log likelihood of the model (held in `log_like` below)
    """
    fail = (None, None, None, None, None)
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return fail
    if not isinstance(k, int) or isinstance(k, bool) or k <= 0:
        return fail
    if X.shape[0] < k:
        return fail
    if (not isinstance(iterations, int) or isinstance(iterations, bool)
            or iterations <= 0):
        return fail
    if (not isinstance(tol, (int, float)) or isinstance(tol, bool)
            or tol < 0):
        return fail
    if not isinstance(verbose, bool):
        return fail

    pi, m, S = initialize(X, k)
    if pi is None or m is None or S is None:
        return fail
    g, log_like = expectation(X, pi, m, S)
    if g is None or log_like is None:
        return fail

    if verbose:
        print("Log Likelihood after 0 iterations: {}".format(
            round(log_like, 5)))

    for i in range(1, iterations + 1):
        pi, m, S = maximization(X, g)
        if pi is None or m is None or S is None:
            return fail
        g, new_l = expectation(X, pi, m, S)
        if g is None or new_l is None:
            return fail

        converged = abs(new_l - log_like) <= tol
        log_like = new_l
        # print every 10 iterations and after the last one that runs
        if verbose and (i % 10 == 0 or converged or i == iterations):
            print("Log Likelihood after {} iterations: {}".format(
                i, round(log_like, 5)))
        if converged:
            break

    return pi, m, S, g, log_like
