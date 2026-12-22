# v2 hist: entry (r,0) counts C0 words of its row and forwards the rest east to (r,1), which counts them.
# Column 0 sums partial histograms north (bins pipelined); (r,1) sends its partial west into (r,0).
# Phase 3 distributes bins: bin j goes to row j%8: south along column 0, then east along row j%8.
C0 = 96
def program(row, col):
    if col >= 2:
        return f'li r2, 8\nloop:\nin r1, W\nout E, r1\nsub r2, r2, 1\nbne r2, 0, loop\nhalt'
    L = []
    if col == 1:
        n = (256 - C0) // 8
        L += [f'li r2, {n}', 'p1:']
        for _ in range(8):
            L += ['in r1, W', 'ld r3, 0(r1)', 'add r3, r3, 1', 'st r3, 0(r1)']
        L += ['sub r2, r2, 1', 'bne r2, 0, p1']
        L += ['li r5, 0', 'p2:']
        for k in range(8):
            L += [f'ld r3, {k}(r5)', 'out W, r3']
        L += ['add r5, r5, 8', 'bne r5, 64, p2']
        # phase 3: forward east
        L += ['li r2, 8', 'p3:', 'in r1, W', 'out E, r1', 'sub r2, r2, 1', 'bne r2, 0, p3', 'halt']
        return '\n'.join(L)
    # col 0
    n = C0 // 8
    L += [f'li r2, {n}', 'p1:']
    for _ in range(8):
        L += ['in r1, W', 'ld r3, 0(r1)', 'add r3, r3, 1', 'st r3, 0(r1)']
    L += ['sub r2, r2, 1', 'bne r2, 0, p1']
    L += [f'li r2, {(256 - C0) // 8}', 'p1b:']
    for _ in range(8):
        L += ['in r1, W', 'out E, r1']
    L += ['sub r2, r2, 1', 'bne r2, 0, p1b']
    # phase 2: sum own + E (partial of (r,1)) + S (chain from below), go north
    L += ['li r5, 0', 'p2:']
    for k in range(8):
        if row == 7:
            L += ['in r6, E', f'ld r3, {k}(r5)', 'add r6, r6, r3']
        else:
            L += ['in r6, S', 'in r7, E', f'ld r3, {k}(r5)', 'add r6, r6, r3', 'add r6, r6, r7']
        if row == 0:
            L += [f'st r6, {64 + k}(r5)']
        else:
            L += ['out N, r6']
    L += ['add r5, r5, 8', 'bne r5, 64, p2']
    # phase 3
    if row == 0:
        L += ['li r5, 0', 'p3:']
        for k in range(8):
            L += [f'ld r3, {64 + k}(r5)', f'out {"E" if k == 0 else "S"}, r3']
        L += ['add r5, r5, 8', 'bne r5, 64, p3']
    else:
        L += ['li r2, 8', 'p3:']
        for p in range(row, 8):
            L += ['in r1, N', f'out {"E" if p == row else "S"}, r1']
        L += ['sub r2, r2, 1', 'bne r2, 0, p3']
    L += ['halt']
    return '\n'.join(L)
