"""实验 15 · 一致性模型。Python 3.9+，只使用标准库。"""
from math import sin, cos, radians, hypot, log, log2, exp, sqrt, tanh, erf
import csv
import sys

out = csv.writer(sys.stdout, lineterminator="\n")
out.writerow(['输出比例 c', '轨迹一致性误差', '干净端误差'])

def emit(x, a, b):
    out.writerow([x, round(a, 10), round(b, 10)])

for c in [0,.25,.5,.75,1,1.25,1.5]:
    def f(t): return c*(1+t)/(1+t)
    emit(c,(f(.25)-f(.75))**2,(f(0)-1)**2)
