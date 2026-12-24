def bon(m):
    """Akar rho di [1,2] dari sum_{k=1}^m rho^-k = 1 (konstanta m-bonacci)."""
    lo,hi=1.0,2.0
    for _ in range(80):
        x=(lo+hi)/2
        if sum(x**-k for k in range(1,m+1))>1:lo=x
        else:hi=x
    return hi
