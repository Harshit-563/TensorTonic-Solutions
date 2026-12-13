def maxpool_forward(X: list, pool_size: int, stride: int) -> list:
    """
    Returns the maximum value from every pooling window.
    """
    # Write code here
    h = len(X)
    w = len(X[0])
    ho = ((h-pool_size)//stride) + 1
    wo = ((w-pool_size)//stride) + 1
    out = []
    for i in range(ho):
        f = []
        for j in range(wo):
            e = X[i*stride][j*stride]
            for a in range(pool_size):
                for b in range(pool_size):
                    e = max(e,X[i*stride+a][j*stride+b])
            f.append(e)
        out.append(f) 
    return out    
                    
                    
            
            