"""实验 05 · 信息瓶颈。Python 3.9+，只使用标准库。"""
from math import sin, cos, radians, hypot, log, log2, exp, sqrt, tanh, erf
import csv
import sys

out = csv.writer(sys.stdout, lineterminator="\n")
out.writerow(['翻转概率', '传方向时的任务信息（比特）', '传位置时的任务信息（比特）'])

def emit(x, a, b):
    out.writerow([x, round(a, 10), round(b, 10)])

for p in [0,.05,.1,.2,.3,.5]: emit(p,1+sum(q*log2(q) for q in (p,1-p) if q),0)
