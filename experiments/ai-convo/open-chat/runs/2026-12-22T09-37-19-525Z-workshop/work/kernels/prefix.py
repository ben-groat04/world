def make(PC, TC, G=2):
    # TC: T columns in westward order (e.g. [7,6,5,4]); wrap from TC[-1] east to TC[0]
    m = len(PC); n = len(TC); per = G*n
    import math
    assert per % m == 0 and 128 % G == 0
    first, last = TC[0], TC[-1]
    def program(row, col):
        L = []; e = L.append; pre = []
        if row == 7:
            if col == last: pre.append('out E, r0')
            elif last < col < first: pre.append('in r1, W'); pre.append('out E, r1')
            elif col == first: pre.append('in r2, W')
        gcode = []
        for g in range(n):
            L = []; e = L.append
            tc = TC[g]
            # wrap-T pass/read positions: sender at g=n-1 (col last); consumers read at slot n-1 (before passing words)
            if row == 7 and g == n-1 and tc != col:
                if last < col < first: e('in r1, W'); e('out E, r1')
                elif col == first: e('in r2, W')
            if tc == col:
                if row == 7:
                    for b in range(G): e(f'in r{5+b}, W')
                    if g > 0: e('in r2, E')
                    tr = ['r2'] + [f'r{9+b}' for b in range(G)]
                    for b in range(G): e(f'add {tr[b+1]}, {tr[b]}, r{5+b}')
                    if g < n-1: e(f'out W, {tr[G]}')
                    else: e(f'out E, {tr[G]}')
                    for b in range(G):
                        e(f'out N, {tr[b]}'); e(f'out E, {tr[b+1]}')
                else:
                    for b in range(G):
                        e('in r3, S')
                        if row > 0: e('out N, r3')
                        e('in r1, W'); e('add r4, r1, r3')
                        e('out E, r4')
            else:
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
            gcode.append('\n'.join(L))
        NG = 128 // G; iters = NG // n; rem = NG % n
        body = '\n'.join(gcode); tail = '\n'.join(gcode[:rem])
        return '\n'.join(pre) + f'\nli r15, {iters}\nloop:\n{body}\nsub r15, r15, 1\nbne r15, 0, loop\n{tail}\nhalt'
    return program

program = make([0,1],[7,6,5],4)
