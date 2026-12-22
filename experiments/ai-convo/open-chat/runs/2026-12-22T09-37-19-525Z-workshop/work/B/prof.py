import sys,random
sys.path.insert(0,'/work/chip'); sys.path.insert(0,'/work/B')
import sim, gen
from kernels import KERNELS
src=open('/work/chip/sim.py').read()
src=src.replace("k[3] = nxt; k[6]","k[3] = nxt; TR.setdefault((r,c,nxt),[]).append(cycle); k[6]")
ns={'TR':{}}
exec(compile(src,'sim2','exec'),ns)
cn=list(range(8)); L=int(sys.argv[1])
make,ans,t=KERNELS['transpose']; x=make(random.Random(1))
p=gen.build(cn,L=L)
got,cyc,busy=ns['run'](p,x,4096)
print(cyc)
# find pc of label O
for (r,c) in [(0,0),(3,0),(3,3),(3,7),(7,7)]:
    t=p(r,c); lines=[l for l in t.split('\n') if l.strip()]
    pcs=[];i=0
    for l in lines:
        if l.endswith(':'): 
            if l=='O:': opc=i
        else: i+=1
    print(r,c,'enter O at',ns["TR"].get((r,c,opc)))
