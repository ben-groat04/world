import sys; sys.path.insert(0,'/work/chip'); sys.path.insert(0,'/work/F')
import random
from kernels import KERNELS, wrap
from sim import run
import gen
def t(PC,SEQ,G=2):
    x=KERNELS['prefix'][0](random.Random(1))
    try:
        o,c,b=run(gen.make(PC,SEQ,G),x,1024)
        print(PC,SEQ,G,c, o==[wrap(v) for v in KERNELS['prefix'][1](x)])
    except Exception as ex: print(PC,SEQ,G,ex)
if __name__=='__main__':
    t([0,1,2,3],[4,5,6,7,7,6,5,4])
    t([0,1],[6,7,7,6])
    t([0,1],[6,7,7,6],4)
    t([0,1,2],[5,6,7,7,6,5],2)
