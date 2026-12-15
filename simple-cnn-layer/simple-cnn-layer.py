import numpy as np


def conv2d(x: list, W: list, b: list) -> np.ndarray:
    """
    Returns the convolved batch as a floating-point NumPy array.

    Assumed shapes:
      - x: (N, C_in, H_in, W_in)
      - W: (C_out, C_in, K_h, K_w)
      - b: (C_out,)
    Output shape:
      - (N, C_out, H_out, W_out), where H_out = H_in - K_h + 1 and W_out = W_in - K_w + 1
    """
    x_arr = np.asarray(x, dtype=np.float64)
    W_arr = np.asarray(W, dtype=np.float64)
    b_arr = np.asarray(b, dtype=np.float64)

    N, C_in, H_in, W_in = x_arr.shape
    C_out, W_c_in, K_h, K_w = W_arr.shape

    if C_in != W_c_in:
        raise ValueError(f"Input channels ({C_in}) must match weight channels ({W_c_in}).")
    if H_in < K_h or W_in < K_w:
        raise ValueError("Kernel dimensions cannot exceed input spatial dimensions.")

    H_out = H_in - K_h + 1
    W_out = W_in - K_w + 1

    # Extract sliding windows of shape (N, C_in, H_out, W_out, K_h, K_w)
    windows = np.lib.stride_tricks.sliding_window_view(x_arr, (K_h, K_w), axis=(2, 3))

    # Sum over input channels and kernel spatial axes:
    # windows: (n, c, i, j, kh, kw) and W_arr: (o, c, kh, kw) -> (n, o, i, j)
    out = np.einsum("ncijkl,ockl->noij", windows, W_arr, optimize=True)

    # Add per-output-channel bias
    out += b_arr[None, :, None, None]

    return out