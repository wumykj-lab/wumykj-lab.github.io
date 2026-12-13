"""实验 20 · 模仿学习。Python 3.9+，只使用标准库。"""
from math import sin, cos, radians, hypot, log, log2, exp, sqrt, tanh, erf
import csv
import sys

out = csv.writer(sys.stdout, lineterminator="\n")
out.writerow(['动作数', '无恢复成功率（%）', '可恢复成功率（%）'])

def emit(x, a, b):
    out.writerow([x, round(a, 10), round(b, 10)])

for h in [1,10,25,50,100,200]: emit(h,100*.99**h,100*.998**h)
