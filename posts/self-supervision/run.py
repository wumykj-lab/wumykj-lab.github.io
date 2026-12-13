"""实验 08 · 自监督学习。Python 3.9+，只使用标准库。"""
from math import sin, cos, radians, hypot, log, log2, exp, sqrt, tanh, erf
import csv
import sys

out = csv.writer(sys.stdout, lineterminator="\n")
out.writerow(['其他副本数量', '独立遮挡可复制率（%）', '整组遮挡可复制率（%）'])

def emit(x, a, b):
    out.writerow([x, round(a, 10), round(b, 10)])

for n in [0,1,3,7,15,31]: emit(n,100*(1-.9**n),0)
