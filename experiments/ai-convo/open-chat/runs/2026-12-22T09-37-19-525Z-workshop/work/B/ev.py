import sys,random
sys.path.insert(0,'/work/chip'); sys.path.insert(0,'/work/B')
from kernels import KERNELS, wrap
from sim import run
import gen
cn=eval(sys.argv[1])
make,ans,t=KERNELS['transpose']
x=make(random.Random(1)); want=ans(x)
got,cyc,busy=run(gen.build(cn,L=int(sys.argv[2]) if len(sys.argv)>2 else 2),x,4096)
print(cyc, got==want)
for r in busy: print(r)
