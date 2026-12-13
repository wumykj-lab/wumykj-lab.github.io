"""实验 17 · 预测式表示学习。Python 3.9+，只使用标准库。"""
from math import sin, cos, radians, hypot, log, log2, exp, sqrt, tanh, erf
import csv
import sys

out = csv.writer(sys.stdout, lineterminator="\n")
out.writerow(['背景坐标数', '位置正确时的均方误差', '位置偏一格时的均方误差'])

def emit(x, a, b):
    out.writerow([x, round(a, 10), round(b, 10)])

for d in [0,1,3,7,15,31,63]: emit(d,d/(1+d),(d+1)/(1+d))
