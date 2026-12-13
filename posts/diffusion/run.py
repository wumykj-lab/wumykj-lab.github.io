"""实验 12 · 扩散模型。Python 3.9+，只使用标准库。"""
from math import sin, cos, radians, hypot, log, log2, exp, sqrt, tanh, erf
import csv
import sys

out = csv.writer(sys.stdout, lineterminator="\n")
out.writerow(['log10 信噪比', '噪声平方误差', '干净信号平方误差'])

def emit(x, a, b):
    out.writerow([x, round(a, 10), round(b, 10)])

for j in [-2,-1,0,1,2]:
    snr=10**j; a=sqrt(snr/(1+snr)); b=sqrt(1-a*a)
    emit(j,.1**2,(b*.1/a)**2)
