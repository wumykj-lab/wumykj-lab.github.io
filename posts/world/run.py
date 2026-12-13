"""实验 19 · 世界模型。Python 3.9+，只使用标准库。"""
from math import sin, cos, radians, hypot, log, log2, exp, sqrt, tanh, erf
import csv
import sys

out = csv.writer(sys.stdout, lineterminator="\n")
out.writerow(['左推比例', '忽略动作的均方误差', '低估幅度的均方误差'])

def emit(x, a, b):
    out.writerow([x, round(a, 10), round(b, 10)])

for p in [0,.005,.01,.02,.05,.1]: emit(p,4*p,.2**2)
