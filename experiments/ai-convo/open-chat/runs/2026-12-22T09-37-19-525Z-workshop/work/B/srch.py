import itertools,gen
cost={'ld':2}
best=[]
for cn in itertools.combinations_with_replacement(range(8),8):
    if max(cn.count(c) for c in set(cn))>3: continue
    try: p=gen.build(list(cn),L=1)
    except Exception: continue
    m=0
    for x in (0,1,2,3):
        for c in range(8):
            t=[l for l in p(x,c).split('\n') if l]
            try: i=t.index('O:')
            except: continue
            m=max(m,sum(cost.get(l.split()[0],1) for l in t[i+1:] if not l.endswith(':')))
    best.append((m,cn))
best.sort(); print(best[:10])
