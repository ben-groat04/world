# Every core passes words from west to east. 128 words per row; the loop body is unrolled 32 times.
BODY = 'in r1, W\nout E, r1\n' * 32
def program(row, col):
    return f'li r2, 4\nloop:\n{BODY}sub r2, r2, 1\nbne r2, 0, loop\nhalt'
