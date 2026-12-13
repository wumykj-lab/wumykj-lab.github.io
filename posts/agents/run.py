"""实验 24 · 智能体与长期规划。Python 3.9+，只使用标准库。"""
from math import sin, cos, radians, hypot, log, log2, exp, sqrt, tanh, erf
import csv
import sys

out = csv.writer(sys.stdout, lineterminator="\n")
out.writerow(['当前正确概率', '直接行动效用', '先澄清效用'])

def emit(x, a, b):
    out.writerow([x, round(a, 10), round(b, 10)])

for p in [.5,.65,.8,.9,.94,.96,.98,1]: emit(p,5*p-4,5*.98-4-.2)
