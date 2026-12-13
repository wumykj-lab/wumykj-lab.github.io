"""实验 16 · 因果表示学习。Python 3.9+，只使用标准库。"""
from math import sin, cos, radians, hypot, log, log2, exp, sqrt, tanh, erf
import csv
import sys

out = csv.writer(sys.stdout, lineterminator="\n")
out.writerow(['误亮概率', '看到灯亮后的减速率（%）', '强制亮灯后的减速率（%）'])

def emit(x, a, b):
    out.writerow([x, round(a, 10), round(b, 10)])

for p in [0,.05,.1,.2,.5,1]: emit(p,100*.2/(.2+.8*p),20)
