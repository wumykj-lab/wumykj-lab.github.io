"""实验 11 · 分数匹配。Python 3.9+，只使用标准库。"""
from math import sin, cos, radians, hypot, log, log2, exp, sqrt, tanh, erf
import csv
import sys

out = csv.writer(sys.stdout, lineterminator="\n")
out.writerow(['观测位置 x', '解析分数', '中心差分分数'])

def emit(x, a, b):
    out.writerow([x, round(a, 10), round(b, 10)])

def lp(x): return log(exp(-2*(x-1)**2)+exp(-2*(x+1)**2))
for i in range(-6,7):
    x=i/5; h=1e-5
    emit(x,4*(tanh(4*x)-x),(lp(x+h)-lp(x-h))/(2*h))
