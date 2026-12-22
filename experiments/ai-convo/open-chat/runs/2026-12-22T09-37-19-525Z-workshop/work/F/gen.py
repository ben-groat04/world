def make(PC, SEQ, G=2):
    m = len(PC); per = G*len(SEQ)
    assert per % m == 0
    def program(row, col):
        L = []; e = L.append
        for g in range(len(SEQ)):
            tc = SEQ[g]
            if tc == col:
                prev = SEQ[g-1]; nxt = SEQ[(g+1) % len(SEQ)]
                if row == 7:
                    if prev == col+1: e('in r2, E')
                    tr = ['r2'] + [f'r{9+b}' for b in range(G)]
                    for b in range(G): e(f'in r{5+b}, W')
                    for b in range(G): e(f'add {tr[b+1]}, {tr[b]}, r{5+b}')
                    if nxt == col+1: e(f'out E, {tr[G]}')
                    elif nxt == col-1: e(f'out W, {tr[G]}')
                    for b in range(G):
                        e(f'out N, {tr[b]}'); e(f'out E, {tr[b+1]}')
                    e(f'mov r2, {tr[G]}')
                else:
                    for b in range(G):
                        e('in r1, W'); e('in r3, S'); e('add r4, r1, r3')
                        if row > 0: e('out N, r3')
                        e('out E, r4')
            else:
                if row == 7 and SEQ[g] == col-1 and SEQ[(g+1)%len(SEQ)] == col: e('in r2, W')
                for b in range(G):
                    j = g*G+b
                    if PC[j % m] == col:
                        e('in r1, W')
                        if row == 0: e('out S, r1')
                        else:
                            e('in r2, N'); e('add r1, r1, r2')
                            if row < 7: e('out S, r1')
                        e('out E, r1')
                    else:
                        e('in r1, W'); e('out E, r1')
        body = '\n'.join(L)
        return f'li r15, {128//per}\nloop:\n{body}\nsub r15, r15, 1\nbne r15, 0, loop\nhalt'
    return program
