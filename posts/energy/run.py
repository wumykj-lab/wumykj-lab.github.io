"""实验 09 · 能量模型。Python 3.9+，只使用标准库。"""
from math import sin, cos, radians, hypot, log, log2, exp, sqrt, tanh, erf
import csv
import sys

out = csv.writer(sys.stdout, lineterminator="\n")
out.writerow(['能垒 H', '右谷目标概率（%）', '20 次内上山概率（%）'])

def emit(x, a, b):
    out.writerow([x, round(a, 10), round(b, 10)])

for h in [0,1,2,4,6,8]: emit(h,100/(2+exp(-h)),100*(1-(1-exp(-h))**20))
