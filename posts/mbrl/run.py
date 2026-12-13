"""实验 21 · 基于模型的强化学习。Python 3.9+，只使用标准库。"""
from math import sin, cos, radians, hypot, log, log2, exp, sqrt, tanh, erf
import csv
import sys

out = csv.writer(sys.stdout, lineterminator="\n")
out.writerow(['候选数', '原评分器期望分', '独立复评期望分'])

def emit(x, a, b):
    out.writerow([x, round(a, 10), round(b, 10)])

for n in [1,2,3,4,6,8,12]: emit(n,1-2**(1-n),0)
