import numpy as np

def ridge_regression(X: list, y: list, lam: float) -> list:
    """
    Returns the ridge-regression weight vector.
    """
    # Write code here
    X = np.asarray(X,dtype=float)
    y = np.asarray(y,dtype=float)
    n = len(X[0])
    I = np.identity(n, dtype=None)
    return np.linalg.inv(X.T @ X + lam*I) @ X.T @ y