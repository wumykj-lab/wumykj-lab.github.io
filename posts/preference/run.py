"""实验 23 · 偏好学习。Python 3.9+，只使用标准库。"""
from math import sin, cos, radians, hypot, log, log2, exp, sqrt, tanh, erf
import csv
import sys

out = csv.writer(sys.stdout, lineterminator="\n")
out.writerow(['独立比较次数', '估计分差', '近似标准误'])

def emit(x, a, b):
    out.writerow([x, round(a, 10), round(b, 10)])

for n in [10,20,50,100,200,500]: emit(n,log(9),sqrt(1/(.9*n)+1/(.1*n)))
