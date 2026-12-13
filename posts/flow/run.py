"""实验 13 · 流匹配。Python 3.9+，只使用标准库。"""
from math import sin, cos, radians, hypot, log, log2, exp, sqrt, tanh, erf
import csv
import sys

out = csv.writer(sys.stdout, lineterminator="\n")
out.writerow(['欧拉步数', '数值终点', '精确终点'])

def emit(x, a, b):
    out.writerow([x, round(a, 10), round(b, 10)])

for n in [1,2,4,8,16,32]:
    x=1.
    for i in range(n):
        t=i/n; x+=x*(2*t-1)/((1-t)**2+t*t)/n
    emit(n,x,1)
