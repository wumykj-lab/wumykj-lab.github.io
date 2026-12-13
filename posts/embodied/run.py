"""实验 22 · 具身智能。Python 3.9+，只使用标准库。"""
from math import sin, cos, radians, hypot, log, log2, exp, sqrt, tanh, erf
import csv
import sys

out = csv.writer(sys.stdout, lineterminator="\n")
out.writerow(['总延迟（毫秒）', '直接抓取误差（毫米）', '速度补偿误差（毫米）'])

def emit(x, a, b):
    out.writerow([x, round(a, 10), round(b, 10)])

for ms in [0,25,50,75,100,150,200]: emit(ms,.4*ms,abs(.4-.35)*ms)
