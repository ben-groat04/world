SEQ = [4,5,6,7,7,6,5,4]
def program(row, col):
    L = []
    e = L.append
    if col < 4:
        for j in range(16):
            if j % 4 == col:
                e('in r1, W')
                if row == 0:
                    e('out S, r1')
                else:
                    e('in r2, N'); e('add r1, r1, r2')
                    if row < 7: e('out S, r1')
                e('out E, r1')
            else:
                e('in r1, W'); e('out E, r1')
    else:
        for j in range(8):
            c = SEQ[j]
            if c != col:
                for _ in range(2): e('in r1, W'); e('out E, r1')
                continue
            prev = SEQ[j-1] if j > 0 else (SEQ[7])
            nxt = SEQ[(j+1) % 8]
            if row == 7:
                if j == 0 and False: pass
                if prev == col - 1: e('in r2, W')
                elif prev == col + 1: e('in r2, E')
                e('out N, r2')
                e('in r1, W'); e('add r4, r2, r1'); e('out N, r4'); e('out E, r4')
                e('in r3, W'); e('add r2, r4, r3'); e('out E, r2')
                if nxt == col + 1: e('out E, r2')
                elif nxt == col - 1: e('out W, r2')
            else:
                for _ in range(2):
                    e('in r1, W'); e('in r3, S'); e('add r4, r1, r3')
                    if row > 0: e('out N, r3')
                    e('out E, r4')
    body = '\n'.join(L)
    return f'li r15, 8\nloop:\n{body}\nsub r15, r15, 1\nbne r15, 0, loop\nhalt'
