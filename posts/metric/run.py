"""实验 04 · 度量学习。Python 3.9+，只使用标准库。"""
from math import sin, cos, radians, hypot, log, log2, exp, sqrt, tanh, erf
import csv
import sys

out = csv.writer(sys.stdout, lineterminator="\n")
out.writerow(['动作权重 w', 'A 的平方距离', 'B 的平方距离'])

def emit(x, a, b):
    out.writerow([x, round(a, 10), round(b, 10)])

for w in [0,1,2,4,5,8]: emit(w, 2**2, w*1**2)
