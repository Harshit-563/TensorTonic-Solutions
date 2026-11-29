import numpy as np

def apply_homogeneous_transform(T: list, points: list) -> np.ndarray:
    """
    Returns transformed points with shape (3,) or (N, 3).
    """

    T = np.array(T)

    pts = np.array(points)

    single_point = pts.ndim == 1
    if single_point:
        pts = pts.reshape(1, 3)

    # Convert to homogeneous coordinates
    ones = np.ones((pts.shape[0], 1))
    pts_h = np.hstack((pts, ones))

    # Apply transform
    transformed_h = (T @ pts_h.T).T

    # Convert back to Cartesian coordinates
    transformed = transformed_h[:, :3] / transformed_h[:, 3:4]

    return transformed[0] if single_point else transformed