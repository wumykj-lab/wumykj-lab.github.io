"""实验 10 · 最优传输。Python 3.9+，只使用标准库。"""
from math import sin, cos, radians, hypot, log, log2, exp, sqrt, tanh, erf
import csv
import sys

out = csv.writer(sys.stdout, lineterminator="\n")
out.writerow(['交换概率', '平均平方速度', '冲突样本占比（0 到 1）'])

def emit(x, a, b):
    out.writerow([x, round(a, 10), round(b, 10)])

for p in [0,.25,.5,.75,1]: emit(p,(1-p)*1+p*9,p)
