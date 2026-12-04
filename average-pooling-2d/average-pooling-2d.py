def average_pooling_2d(X: list, pool_size: int) -> list:
    """
    Returns non-overlapping average-pooled windows.
    """
    rows, cols = len(X), len(X[0])
    result = []

    for i in range(0, rows, pool_size):
        row = []
        for j in range(0, cols, pool_size):
            total = 0

            for r in range(i, i + pool_size):
                for c in range(j, j + pool_size):
                    total += X[r][c]

            row.append(total / (pool_size * pool_size))

        result.append(row)

    return result