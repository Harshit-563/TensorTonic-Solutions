import numpy as np

def apply_homogeneous_transform(T: list, points: list) -> np.ndarray:
    T = np.asarray(T, dtype=float)
    points = np.asarray(points, dtype=float)

    single = points.ndim == 1
    points = np.atleast_2d(points)

    points_h = np.hstack((points, np.ones((points.shape[0], 1))))

    result = (T @ points_h.T).T

    result = result[:, :3]

    return result[0] if single else result