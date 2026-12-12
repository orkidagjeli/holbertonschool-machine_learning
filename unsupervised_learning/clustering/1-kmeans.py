#!/usr/bin/env python3
"""Module for performing K-means clustering."""

import numpy as np


def kmeans(X, k, iterations=1000):
    """
    Perform K-means clustering on a dataset.

    X is a numpy.ndarray of shape (n, d) containing the dataset.
    k is a positive integer representing the number of clusters.
    iterations is the maximum number of iterations.

    Centroids are initialized using a multivariate uniform
    distribution. Each data point is assigned to its nearest
    centroid, and the centroids are updated using the mean
    of the points assigned to each cluster.

    Empty clusters are reinitialized randomly.

    Returns:
        C: numpy.ndarray of shape (k, d) containing the centroids.
        clss: numpy.ndarray of shape (n,) containing cluster labels.
        Returns None, None if the input is invalid.
    """
    # Validate the input
    if (not isinstance(X, np.ndarray) or X.ndim != 2
            or not isinstance(k, int) or k <= 0
            or not isinstance(iterations, int) or iterations <= 0
            or k > X.shape[0]):
        return None, None

    # Get the number of data points and dimensions
    n, d = X.shape

    # Initialize centroids randomly within the data range
    C = np.random.uniform(
        np.min(X, axis=0),
        np.max(X, axis=0),
        size=(k, d)
    )

    # Repeat the clustering process
    for _ in range(iterations):

        # Calculate distances between every point and centroid
        distances = np.linalg.norm(
            X[:, np.newaxis, :] - C[np.newaxis, :, :],
            axis=2
        )

        # Assign each point to its nearest centroid
        clss = np.argmin(distances, axis=1)

        # Create a copy of the current centroids
        C_prev = C.copy()

        # Update each centroid using the mean of its assigned points
        for j in range(k):
            points = X[clss == j]

            if points.shape[0] == 0:
                # Reinitialize an empty cluster's centroid
                C[j] = np.random.uniform(
                    np.min(X, axis=0),
                    np.max(X, axis=0)
                )
            else:
                # Calculate the mean of the assigned points
                C[j] = np.mean(points, axis=0)

        # Stop if the centroids have not changed
        if np.array_equal(C, C_prev):
            break

    # Reassign points using the final centroids
    distances = np.linalg.norm(
        X[:, np.newaxis, :] - C[np.newaxis, :, :],
        axis=2
    )
    clss = np.argmin(distances, axis=1)

    return C, clss
