"""Radius umpan pada Tabel 1 Gaona, Guisasola, dan Baeza (2025); angka disalin dari lab/code/L-001/data_terbit.py."""
import numpy as np
from radius_umpan import radius, dapat_menang
X = np.array([[152,2.7,86.2,76.7,77.1,63.4,33.1,7.7,1.8,9.9],[164.6,2.7,86.1,77,82.3,63.8,32.9,4.2,1.6,9.9],
              [194.6,12.7,85.9,50.5,70.5,86,49,6.4,1.4,18.1],[269.4,3.2,85.8,72,86.5,87.3,35.6,4.2,1.3,10.9]])
b = np.array([0,0,1,1,1,0,0,0,0,0], bool); nama = ["A2/O-S","A2/O-D","BARD","UCT"]
lo, hi = X.min(0), X.max(0); T = (X-lo)/(hi-lo); T[:, b] = 1-T[:, b]
for i in range(4):
    lb, ub, s = radius(T, np.full(10, .1), i)
    print(nama[i], 'dapat dimenangkan:', dapat_menang(T, i), 'radius', lb, ub, None if s is None else np.round(1/s-1, 3))
