# hist v1: stage 1 value-owned counting along rows, stage 2 column sums down, stage 3 scatter north, stage 4 output east.
def program(row, col):
    HI = 8 * col + 8 if col < 7 else 64   # core owns values below HI (those above it were relayed)
    E = col < 7
    L = ['li r14, 16', 'loop:']
    for u in range(16):
        L += ['in r1, W', f'blt r1, {HI}, own{u}']
        if E: L.append('out E, r1')
        L.append(f'nx{u}:')
    L += ['sub r14, r14, 1', 'bne r14, 0, loop']
    # stage 2: column sums, row 0 down to row 7
    for k in range(8):
        off = 8 * col + k
        if row == 0:
            L += [f'ld r4, {off}(r0)', 'out S, r4']
        else:
            L += ['in r4, N', f'ld r5, {off}(r0)', 'add r5, r5, r4']
            L += ['out S, r5'] if row < 7 else [f'st r5, {off}(r0)']
    # stage 3: row 7 sends bins 0..6 north; row r forwards r items and keeps bin 8c+r
    if row == 7:
        for k in range(7):
            L += [f'ld r4, {8 * col + k}(r0)', 'out N, r4']
    else:
        for i in range(row):
            L += ['in r4, S', 'out N, r4']
        L += ['in r4, S', f'st r4, {8 * col + row}(r0)']
    # stage 4: row r emits its bins from columns 0..7 in order, relaying west items east
    for i in range(col):
        L += ['in r4, W', 'out E, r4']
    L += [f'ld r4, {8 * col + row}(r0)', 'out E, r4', 'halt']
    if E:
        for u in range(16):
            L += [f'own{u}:', 'ld r3, 0(r1)', 'add r3, r3, 1', 'st r3, 0(r1)', 'out E, 64', f'jmp nx{u}']
    else:
        for u in range(16):
            L += [f'own{u}:', 'ld r3, 0(r1)', 'add r3, r3, 1', 'st r3, 0(r1)', f'jmp nx{u}']

    return '\n'.join(L)
