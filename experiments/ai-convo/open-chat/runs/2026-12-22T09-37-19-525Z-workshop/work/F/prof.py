import sys; sys.path.insert(0,'/work/chip'); sys.path.insert(0,'/work/F')
import random, collections
from kernels import KERNELS
import sim2, gen
def prof(prog, keys=()):
    x=KERNELS['prefix'][0](random.Random(1))
    o,c,b=sim2.run(prog,x,1024); print(c)
    tot=collections.Counter()
    for (r,cc,pc),v in sim2.ST.items(): tot[(r,cc)]+=v
    for r in range(8): print([tot[(r,cc)] for cc in range(8)])
    for key in keys:
        lines=[l for l in prog(*key).split('\n') if not l.endswith(':')]
        print(key,[(pc,lines[pc],v) for (r,cc,pc),v in sorted(sim2.ST.items()) if (r,cc)==key and v>30])
if __name__=='__main__':
    prof(gen.make([0,1],[6,7,7,6],4),[(0,0),(0,6),(7,6),(7,7),(3,7)])
