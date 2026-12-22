# Fully unrolled: 128 in/out pairs, no halt needed (run ends when all output leaves)
BODY = 'in r1, W\nout E, r1\n' * 128
def program(row, col):
    return BODY
