#!/usr/bin/env python3
"""Module for the Expectation Maximization algorithm."""

import numpy as np

initialize = __import__('4-initialize').initialize
expectation = __import__('6-expectation').expectation
maximization = __import__('7-maximization').maximization


def expectation_maximization(X, k, iterations=1000, tol=1e-5,
                             verbose=False):
    """
    Perform the Expectation Maximization algorithm for a GMM.

    X is a numpy.ndarray of shape (n, d).
    k is a positive integer representing the number of clusters.
    iterations is the maximum number of iterations.
    tol is the tolerance for the log likelihood.
    verbose determines whether progress is printed.

    Returns:
        pi: Cluster priors of shape (k,).
        m: Cluster means of shape (k, d).
        S: Covariance matrices of shape (k, d, d).
        g: Posterior probabilities of shape (k, n).
        log_likelihood: Final log likelihood.
        Returns None values on failure.
    """
    if (not isinstance(X, np.ndarray) or X.ndim != 2
            or X.shape[0] == 0 or X.shape[1] == 0
            or not isinstance(k, int) or k <= 0
            or not isinstance(iterations, int) or iterations <= 0
            or not isinstance(tol, (int, float)) or tol < 0
            or not isinstance(verbose, bool)):
        return None, None, None, None, None

    # Initialize the GMM parameters
    pi, m, S = initialize(X, k)

    if pi is None or m is None or S is None:
        return None, None, None, None, None

    # Calculate the initial posterior probabilities
    g, log_likelihood = expectation(X, pi, m, S)

    if g is None or log_likelihood is None:
        return None, None, None, None, None

    if verbose:
        print("Log Likelihood after 0 iterations: {:.5f}".format(
            log_likelihood
        ))

    # Perform the EM algorithm
    for i in range(iterations):
        previous_likelihood = log_likelihood

        # Update the GMM parameters
        pi, m, S = maximization(X, g)

        if pi is None or m is None or S is None:
            return None, None, None, None, None

        # Recalculate posterior probabilities
        g, log_likelihood = expectation(X, pi, m, S)

        if g is None or log_likelihood is None:
            return None, None, None, None, None

        # Check convergence
        converged = abs(
            log_likelihood - previous_likelihood
        ) <= tol

        if verbose and ((i + 1) % 10 == 0 or converged
                        or i + 1 == iterations):
            print("Log Likelihood after {} iterations: {:.5f}".format(
                i + 1, log_likelihood
            ))

        if converged:
            break

    return pi, m, S, g, log_likelihood
