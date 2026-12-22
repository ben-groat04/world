# v1 hist: rows count their own words in column 0 (phase 1), partial histograms are summed up column 0 northwards (phase 2), then the 64 bins are routed south/east to the output rows (phase 3).
def program(row, col):
    if col >= 1:
        return f'li r2, 8\nloop:\nin r1, W\nout E, r1\nsub r2, r2, 1\nbne r2, 0, loop\nhalt'
    L = []
    # phase 1: count own 256 words into memory[0..63]
    L += ['li r2, 32', 'p1:']
    for _ in range(8):
        L += ['in r1, W', 'ld r3, 0(r1)', 'add r3, r3, 1', 'st r3, 0(r1)']
    L += ['sub r2, r2, 1', 'bne r2, 0, p1']
    # phase 2: sum upwards, bin by bin
    L += ['li r5, 0', 'p2:']
    for k in range(8):
        if row == 7:
            L += [f'ld r3, {k}(r5)', 'out N, r3']
        elif row == 0:
            L += ['in r6, S', f'ld r3, {k}(r5)', 'add r6, r6, r3', f'st r6, {64 + k}(r5)']
        else:
            L += ['in r6, S', f'ld r3, {k}(r5)', 'add r6, r6, r3', 'out N, r6']
    L += ['add r5, r5, 8', 'bne r5, 64, p2']
    # phase 3: distribute bins; bin j belongs to row j%8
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
