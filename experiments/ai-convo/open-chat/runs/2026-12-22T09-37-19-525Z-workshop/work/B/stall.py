import sys,random
sys.path.insert(0,'/work/chip'); sys.path.insert(0,'/work/B')
import gen
from kernels import KERNELS
src=open('/work/chip/sim.py').read()
src=src.replace("                    continue\n                R[i[1]] = s[-1]","                    ST[(r,c,'in'+i[2],pc)]=ST.get((r,c,'in'+i[2],pc),0)+1; continue\n                R[i[1]] = s[-1]")
src=src.replace("if len(s) >= 4: continue","if len(s) >= 4:\n                        ST[(r,c,'out'+i[1],pc)]=ST.get((r,c,'out'+i[1],pc),0)+1; continue")
ns={'ST':{}}
exec(compile(src,'sim2','exec'),ns)
cn=eval(sys.argv[2]); L=int(sys.argv[1])
make,ans,t=KERNELS['transpose']; x=make(random.Random(1))
got,cyc,busy=ns['run'](gen.build(cn,L=L),x,4096)
print(cyc)
import collections
tot=collections.defaultdict(int)
for (r,c,k,pc),v in ns['ST'].items(): tot[(r,c,k[:3]+k[3:])]+=v
for r in (3,):
  for c in range(8):
    print(r,c,{k[2]:v for k,v in tot.items() if k[0]==r and k[1]==c})
