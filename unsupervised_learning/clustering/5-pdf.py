#!/usr/bin/env python3
"""Module for calculating the PDF of a Gaussian distribution."""

import numpy as np


def pdf(X, m, S):
    """
    Calculate the probability density function of a Gaussian distribution.

    X is a numpy.ndarray of shape (n, d).
    m is a numpy.ndarray of shape (d,).
    S is a numpy.ndarray of shape (d, d).

    Returns:
        A numpy.ndarray of shape (n,) containing PDF values,
        or None if the inputs are invalid.
    """
    if (not isinstance(X, np.ndarray) or X.ndim != 2
            or not isinstance(m, np.ndarray) or m.ndim != 1
            or not isinstance(S, np.ndarray) or S.ndim != 2):
        return None

    n, d = X.shape

    if (n == 0 or d == 0 or m.shape[0] != d
            or S.shape != (d, d)):
        return None

    try:
        det = np.linalg.det(S)

        if det <= 0:
            return None

        inv = np.linalg.inv(S)

        # Calculate the difference between each point and the mean
        diff = X - m

        # Calculate the exponent of the Gaussian PDF
        exponent = np.sum((diff @ inv) * diff, axis=1)

        # Calculate the normalization constant
        constant = 1 / (
            np.sqrt((2 * np.pi) ** d * det)
        )

        # Calculate the probability density
        P = constant * np.exp(-0.5 * exponent)

        # Set the minimum probability value
        P = np.maximum(P, 1e-300)

        return P

    except np.linalg.LinAlgError:
        return None
