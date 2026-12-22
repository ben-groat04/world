import sys; sys.path.insert(0,'/work/chip'); sys.path.insert(0,'/work/F')
import random, itertools
from kernels import KERNELS, wrap
from sim import run
import gen2
x=KERNELS['prefix'][0](random.Random(1)); want=[wrap(v) for v in KERNELS['prefix'][1](x)]
res=[]
def t(name,p):
    try:
        o,c,b=run(p,x,1024)
        if o==want: res.append((c,name)); print(c,name,flush=True)
    except Exception as ex: pass
PCs=[[0,1],[0,1,2],[0,1,2,3],[0,2],[0,1,2,3,4],[0,1,2,3,4,5],[0,1,3],[0,2,3]]
TCs=[[7,6],[7,6,5],[7,6,5,4],[7,5],[7,6,5,4,3],[7,6,4]]
for PC in PCs:
    for TC in TCs:
        if set(PC)&set(TC) or max(PC)>=min(TC): continue
        for G in (2,4,8):
            n=len(TC); per=G*n
            if per%len(PC): continue
            t(('g2',PC,TC,G),gen2.make(PC,TC,G))
print(sorted(res)[:5])
