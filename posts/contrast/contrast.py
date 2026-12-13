"""Python 3.9+, no dependencies. Symmetry reduces eight queries to one."""
import math,csv,sys
def loss(a,p,t):
    # candidate coordinates: action match, background match
    scores=[a*i+(1-a)*j for i in [0,1] for j in [0,0,0,1]]
    return math.log(sum(math.exp(s/t) for s in scores))-(a+(1-a)*p)/t

def fit(p,t):
    a=min(range(10001),key=lambda k:loss(k/10000,p,t))/10000
    return [p,t,a,round(loss(a,p,t),5),round(2*a-1,4)]
if __name__=='__main__':
    assert fit(1,.2)[2]<.5<fit(.25,.2)[2]
    w=csv.writer(sys.stdout)
    w.writerow(['same_bg','temperature','action_weight','loss','conflict_margin'])
    for p in [1,.95,.9,.75,.5,.25]:
        for t in [.1,.2,.5]: w.writerow(fit(p,t))
