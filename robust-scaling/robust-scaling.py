def robust_scaling(values: list) -> list:
    """
    Returns values centered by the median and scaled by the interquartile range.
    """
    a = sorted(values)
    n = len(a)
    q3 = sum(a[(n + 1) // 2:])/len(a[(n + 1) // 2:]) if len(a[(n + 1) // 2:]) != 0 else 0
    q1 = sum(a[0:n//2])/len(a[0:n//2]) if len(a[0:n//2]) != 0 else 0
    q2 = a[n//2] if (n%2==1) else (a[n//2 - 1] + a[n//2]) / 2
    xs = []
    for i in range(n):
        xs.append((values[i]-q2)/(q3 - q1) if (q3-q1)!= 0 else 0)
    return xs
    