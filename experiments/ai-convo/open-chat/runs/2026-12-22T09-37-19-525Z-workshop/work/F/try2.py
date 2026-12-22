import sys; sys.path.insert(0,'/work/chip'); sys.path.insert(0,'/work/F')
import random
from kernels import KERNELS, wrap
from sim import run
import gen2
def t(PC,TC,G=2):
    x=KERNELS['prefix'][0](random.Random(1))
    try:
        o,c,b=run(gen2.make(PC,TC,G),x,1024)
        print(PC,TC,G,c, o==[wrap(v) for v in KERNELS['prefix'][1](x)])
    except Exception as ex: print(PC,TC,G,ex)
if __name__=='__main__':
    t([0,1,2,3],[7,6,5,4],2)
    t([0,1,2,3],[7,6,5,4],4)
    t([0,1,2,3],[7,6,5,4],1)
