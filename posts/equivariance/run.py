"""实验 07 · 等变学习。Python 3.9+，只使用标准库。"""
from math import sin, cos, radians, hypot, log, log2, exp, sqrt, tanh, erf
import csv
import sys

out = csv.writer(sys.stdout, lineterminator="\n")
out.writerow(['图像旋转角度（度）', '固定方向误差', '同步旋转误差'])

def emit(x, a, b):
    out.writerow([x, round(a, 10), round(b, 10)])

for d in [0,30,60,90,120,150,180]: emit(d,hypot(cos(radians(d))-1,sin(radians(d))),0)
