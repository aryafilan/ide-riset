"""Fungsi bersama L-009."""
import numpy as np
def sigma(A):
    n=len(A); r=A[0].sum(); B=A-r*np.ones((n,n))/n     # nilai eigen pada 1^perp; vektor 1 menjadi 0
    ev=sorted(abs(np.linalg.eigvalsh(B))); ev.pop(0)   # buang nol milik vektor 1
    return ev[0]
