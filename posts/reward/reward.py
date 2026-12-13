"""Exact KL-regularized three-action policy; Python 3.9+."""
import csv,sys,math
def policy(k,proxy):
    x=[p*math.exp(k*r) for p,r in zip([.1,.01,.89],proxy)]
    return [v/sum(x) for v in x]
def measure(k,proxy):
    a,b,c=policy(k,proxy)
    return [k,*[round(v,6) for v in (a,b,c,a*proxy[0]+b*proxy[1],a+b)]]
if __name__=='__main__':
    assert abs(sum(policy(8,[.8,1,0]))-1)<1e-9
    w=csv.writer(sys.stdout)
    w.writerow(['verifier','strength','true_success','shortcut','failure','proxy_reward','completion'])
    for name,r in [('biased',[.8,1,0]),('tie',[1,1,0]),('exact',[1,0,0])]:
        for k in [0,2,4,6,8,12,16,24]: w.writerow([name,*measure(k,r)])
