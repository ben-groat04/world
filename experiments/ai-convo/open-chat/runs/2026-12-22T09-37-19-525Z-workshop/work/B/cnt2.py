import sys,gen
cn=eval(sys.argv[1]); p=gen.build(cn,L=1)
cost={'ld':2}
for x in range(8):
  row=[]
  for c in range(8):
    t=[l for l in p(x,c).split('\n') if l]
    i=t.index('O:'); body=t[i+1:]
    row.append(sum(cost.get(l.split()[0],1) for l in body if not l.endswith(':')))
  print(x,row)
