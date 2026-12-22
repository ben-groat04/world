import sys
def build(cn, L=2, U=16):
    base={}; used={}; idx={}
    for n in range(8):
        base[n]=used.get(cn[n],0); used[cn[n]]=base[n]+64; idx[n]=sum(1 for k in range(n) if cn[k]==cn[n])
    def S0(x,c,r,off):   # round position r (0..7), off = address offset in words (0 or 8)
        o=[]
        for n in range(8):
            if cn[n]!=c: continue
            sr=5+2*(r%4)+idx[n]
            for s in range(8):
                lo,hi=min(r,s),max(r,s)
                if not lo<=x<=hi: continue
                fromdir='N' if r<s else 'S'; todir='S' if s>r else 'N'
                if x==r:
                    a=f'{base[n]+s}(r2)' if off==0 else f'{base[n]+s+off}(r2)'
                    if s==r: o.append(f'ld r{sr}, {a}')
                    else: o += [f'ld r1, {a}', f'out {todir}, r1']
                elif x==s: o.append(f'in r{sr}, {fromdir}')
                else: o += [f'in r1, {fromdir}', f'out {todir}, r1']
        return o
    def S1(x,c,r):
        o=[]
        for n in range(8):
            if cn[n]<c: o += ['in r1, W','out E, r1']
            elif cn[n]==c:
                o.append(f'out E, r{5+2*(r%4)+idx[n]}')
        return o
    def prog(x,c):
        Lp=[]
        n=0; lab=0
        while n<8:
            if cn[n]>c:
                k=0
                while n<8 and cn[n]>c: k+=64; n+=1
                lab+=1
                Lp.append(f'li r3, {k//U}'); Lp.append(f'f{lab}:')
                Lp += ['in r1, W','out E, r1']*U
                Lp += ['sub r3, r3, 1', f'bne r3, 0, f{lab}']
            elif cn[n]==c:
                lab+=1
                Lp.append(f'li r3, {base[n]}'); Lp.append(f'li r4, {base[n]+8}')
                Lp.append(f's{lab}:')
                for m in range(8): Lp += ['in r1, W', f'st r1, {8*m}(r3)']
                Lp += ['add r3, r3, 1', f'bne r3, r4, s{lab}']
                n+=1
            else: n+=1
        Lp += ['li r2, 0']
        for r in range(L): Lp += S0(x,c,r,0)
        Lp.append('O:')
        for r in range(8):
            rr=r+L
            Lp += S0(x,c,rr%8,8 if rr>=8 else 0) if False else S0x(x,c,rr,S0)
            Lp += S1(x,c,r)
        Lp += ['add r2, r2, 8','bne r2, 64, O','halt']
        return '\n'.join(Lp)
    def S0x(x,c,rr,S0):
        return S0(x,c,rr%8, 8 if rr>=8 else 0)
    return prog
if __name__=='__main__':
    cn=eval(sys.argv[1]) if len(sys.argv)>1 else list(range(8))
    p=build(cn)
    print(max(len(p(x,c).split('\n')) for x in range(8) for c in range(8)))
