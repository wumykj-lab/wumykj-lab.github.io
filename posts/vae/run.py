"""实验 14 · 变分自编码器。Python 3.9+，只使用标准库。"""
from math import sin, cos, radians, hypot, log, log2, exp, sqrt, tanh, erf
import csv
import sys

out = csv.writer(sys.stdout, lineterminator="\n")
out.writerow(['均值绝对值 m', '后验误分类率（%）', '先验覆盖指定区间（%）'])

def emit(x, a, b):
    out.writerow([x, round(a, 10), round(b, 10)])

def c(x): return (1+erf(x/sqrt(2)))/2
for m in [0,.5,1,1.5,2,3,4]:
    mass=2*(c(m+.5)-c(max(0,m-.5)))
    emit(m,100*c(-2*m),100*mass)
