def simple_moving_average(values: list, window_size: int) -> list:
    """
    Returns the mean of every complete sliding window.
    """
    sma = []
    for i in range(len(values)-window_size+1):
        a = 0.0
        for j in range(window_size):
            a+=values[i+j]
        sma.append(a/window_size)
    return sma     
            