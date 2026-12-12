#!/usr/bin/env python3
"""Module for agglomerative clustering."""

import scipy.cluster.hierarchy
import matplotlib.pyplot as plt


def agglomerative(X, dist):
    """
    Perform agglomerative clustering using Ward linkage.

    X is a numpy.ndarray of shape (n, d).
    dist is the maximum cophenetic distance.

    Returns:
        clss: A numpy.ndarray of shape (n,) containing
              the cluster indices for each data point.
        None if the inputs are invalid.
    """
    if (not hasattr(X, 'shape') or len(X.shape) != 2
            or X.shape[0] == 0 or X.shape[1] == 0
            or not isinstance(dist, (int, float))
            or dist < 0):
        return None

    if not all(map(lambda x: isinstance(x, (int, float)),
                   X.flatten())):
        return None

    if X.shape[0] < 2:
        return None

    # Perform hierarchical clustering using Ward linkage.
    hierarchy = scipy.cluster.hierarchy.linkage(X, method='ward')

    # Display the dendrogram with colored clusters.
    scipy.cluster.hierarchy.dendrogram(
        hierarchy,
        color_threshold=dist
    )

    # Assign cluster labels using the distance threshold.
    clss = scipy.cluster.hierarchy.fcluster(
        hierarchy,
        dist,
        criterion='distance'
    )

    # Convert cluster labels to start at zero.
    clss = clss - 1

    plt.show()

    return clss
