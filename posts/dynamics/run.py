"""实验 18 · 动力系统学习。Python 3.9+，只使用标准库。"""
from math import sin, cos, radians, hypot, log, log2, exp, sqrt, tanh, erf
import csv
import sys

out = csv.writer(sys.stdout, lineterminator="\n")
out.writerow(['预测步数', '甲的速度误差', '乙的速度误差'])

def emit(x, a, b):
    out.writerow([x, round(a, 10), round(b, 10)])

for h in [1,5,10,20,30,40,60,100]: emit(h,abs(1.01**h-.99**h),abs(.96**h-.99**h))
