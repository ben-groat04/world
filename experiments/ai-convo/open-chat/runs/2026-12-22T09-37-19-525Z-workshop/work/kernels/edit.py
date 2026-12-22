def pos(k):
    col=k//8; idx=k%8
    return (idx if col%2==0 else 7-idx, col)
STAGE={pos(k):k for k in range(64)}
def dirto(a,b):
    (r1,c1),(r2,c2)=a,b
    if r2==r1+1: return 'S'
    if r2==r1-1: return 'N'
    if c2==c1+1: return 'E'
    if c2==c1-1: return 'W'
    raise Exception('not adj')
BACK={'N':'S','S':'N','E':'W','W':'E'}
def program(x,c):
    k=STAGE[(x,c)]
    L=[]
    # ---- a phase: words (t,r) in key order
    for t in range(16):
        for r in range(8):
            C=t//2; kk=4*t+r//2; R,_=pos(kk); slot=r%2
            if x==r and c<=C:
                L.append('in r1, W')
                if c<C: L.append('out E, r1')
                else:
                    if x==R: L.append(f'st r1, {slot}(r0)')
                    else: L.append(f'out {"S" if R>r else "N"}, r1')
            elif c==C and x!=r and min(r,R)<=x<=max(r,R):
                L.append(f'in r1, {"N" if R>r else "S"}')
                if x==R: L.append(f'st r1, {slot}(r0)')
                else: L.append(f'out {"S" if R>r else "N"}, r1')
    # ---- b phase (col 0 only)
    if c==0:
        if x==0:
            L += ['li r15, 8','li r14, 16','bl:']
            L += ['in r1, W','shl r1, r1, 1','st r1, 0(r15)']
            for t in range(1,8): L += ['in r1, S','shl r1, r1, 1',f'st r1, {t}(r15)']
            L += ['add r15, r15, 8','sub r14, r14, 1','bne r14, 0, bl']
        else:
            L += ['li r14, 16','bl:','in r1, W','out N, r1']
            for t in range(x+1,8): L += ['in r1, S','out N, r1']
            L += ['sub r14, r14, 1','bne r14, 0, bl']
    # ---- DP init
    L += ['ld r2, 0(r0)','ld r3, 1(r0)']
    for rg in ('r2','r3'):
        L += [f'shl {rg}, {rg}, 1','li r13, 1',f'shl {rg}, r13, {rg}',f'add {rg}, {rg}, 85']
    for rg in ('r7','r8','r9','r10','r11','r12'): L.append(f'li {rg}, 0')
    prev = dirto((x,c),pos(k-1)) if k>0 else None   # side of the queue from previous stage
    nxt = dirto((x,c),pos(k+1)) if k<63 else None
    if k==0: L += ['li r15, 8']
    L += ['li r14, 16','dp:']
    for j in range(8):
        p=j%2; U=f'r{7+p}'; Up=f'r{8-p}'; V1=f'r{9+p}'; V1p=f'r{10-p}'; V2=f'r{11+p}'; V2p=f'r{12-p}'
        if k==0: L += [f'ld r4, {j}(r15)']
        else: L += [f'in r4, {prev}']
        if nxt: L += [f'out {nxt}, r4']
        L += ['shr r5, r2, r4','and r5, r5, 3','shr r6, r3, r4','and r6, r6, 3']
        if k==0:
            L += ['sub r5, r0, r5']                    # t1 = 0 - h1 (gD1 = 0)
            L += ['min r13, r0, '+V1p]                  # u1 = min(U=0, L1)
        else:
            L += [f'in {U}, {prev}', f'sub r5, {Up}, r5', f'min r13, {U}, {V1p}']
        L += [f'min {V1}, r13, r5', f'sub r6, {V1p}, r6', f'min r13, {V1}, {V2p}', f'min {V2}, r13, r6']
        if nxt: L += [f'out {nxt}, {V2}']
    if k==0: L += ['add r15, r15, 8']
    L += ['sub r14, r14, 1','bne r14, 0, dp']
    if k==63: L += ['add r1, r12, 256','out E, r1']
    L.append('halt')
    return '\n'.join(L)
