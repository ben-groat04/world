BODY = 'in r1, W\nout E, r1\n' * 64
def program(row, col):
    return f'li r2, 2\nloop:\n{BODY}sub r2, r2, 1\nbne r2, 0, loop\nhalt'
