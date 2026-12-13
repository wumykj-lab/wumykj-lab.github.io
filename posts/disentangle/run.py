"""实验 06 · 解耦表示学习。Python 3.9+，只使用标准库。"""
from math import sin, cos, radians, hypot, log, log2, exp, sqrt, tanh, erf
import csv
import sys

out = csv.writer(sys.stdout, lineterminator="\n")
out.writerow(['旋转角度（度）', '身份变化', '动作变化'])

def emit(x, a, b):
    out.writerow([x, round(a, 10), round(b, 10)])

for d in [0,15,30,45,60,75,90]: emit(d,abs(sin(radians(d))),abs(cos(radians(d))))
