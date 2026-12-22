ST={}
TS=[[] for _ in range(8)]
import sys; sys.path.insert(0,"/work/chip")
from kernels import wrap
SIDE = {'N': (-1, 0), 'E': (0, 1), 'S': (1, 0), 'W': (0, -1)}; BACK = {'N': 'S', 'S': 'N', 'E': 'W', 'W': 'E'}
ALU = {'add': lambda a, b: a + b, 'sub': lambda a, b: a - b, 'mul': lambda a, b: a * b, 'and': lambda a, b: a & b, 'or': lambda a, b: a | b, 'xor': lambda a, b: a ^ b,
       'shl': lambda a, b: a << (b & 31), 'shr': lambda a, b: a >> (b & 31), 'min': min, 'max': max}
BR = {'beq': lambda a, b: a == b, 'bne': lambda a, b: a != b, 'blt': lambda a, b: a < b, 'bge': lambda a, b: a >= b}
class ChipError(Exception): pass
def assemble(text):
    lines, labels = [], {}
    for raw in text.splitlines():
        s = raw.split('#')[0].strip()
        if not s: continue
        if s.endswith(':'): labels[s[:-1]] = len(lines)
        else: lines.append(s)
    if len(lines) > 256: raise ChipError(f'{len(lines)} instructions, the limit is 256')
    def reg(t):
        if t[:1] != 'r' or not t[1:].isdigit() or int(t[1:]) > 15: raise ChipError(f'bad register {t!r}')
        return int(t[1:])
    def val(t): return (True, reg(t)) if t[:1] == 'r' else (False, int(t, 0))
    def addr(t): k, a = t.rstrip(')').split('('); return int(k or '0', 0), reg(a)
    prog = []
    for s in lines:
        op, *rest = s.split(None, 1); a = [x.strip() for x in rest[0].split(',')] if rest else []
        try:
            if op in ALU: prog.append(('alu', reg(a[0]), reg(a[1]), *val(a[2]), ALU[op], 2 if op == 'mul' else 1))
            elif op == 'li': prog.append(('alu', reg(a[0]), 0, False, int(a[1], 0), ALU['add'], 1))
            elif op == 'mov': prog.append(('alu', reg(a[0]), reg(a[1]), False, 0, ALU['add'], 1))
            elif op in ('ld', 'st'): prog.append((op, reg(a[0]), *addr(a[1])))
            elif op in BR: prog.append(('br', reg(a[0]), *val(a[1]), labels[a[2]], BR[op]))
            elif op == 'jmp': prog.append(('jmp', labels[a[0]]))
            elif op == 'in': SIDE[a[1]]; prog.append(('in', reg(a[0]), a[1]))
            elif op == 'out': SIDE[a[0]]; prog.append(('out', a[0], *val(a[1])))
            elif op == 'halt': prog.append(('halt',))
            else: raise ChipError('no such instruction')
        except ChipError as e: raise ChipError(f'{s!r}: {e}') from None
        except Exception: raise ChipError(f'cannot read {s!r}') from None
    return prog
def run(program, words, n_out, limit=200000):
    """program(row, col) -> assembly text. Returns (output words, cycles, per-core busy cycles)."""
    progs, q, cores = {}, {}, []
    for r in range(8):
        for c in range(8):
            t = program(r, c)
            if t not in progs: progs[t] = assemble(t)
            for s in 'NESW': q[r, c, s] = []
            cores.append([r, c, progs[t], 0, [0] * 16, [0] * 256, 0, 0]) # row, col, program, pc, registers, memory, busy until, busy cycles
    for r in range(8): q[r, 0, 'W'] = list(reversed(words[r::8]))
    out, want, left, cycle = [[] for _ in range(8)], [len(range(r, n_out, 8)) for r in range(8)], n_out, 0
    live = list(cores)
    while left:
        cycle += 1; moved = False; push, pop, alive = [], [], []
        for k in live:
            if k[6] >= cycle: moved = True; alive.append(k); k[7] += 1; continue
            r, c, prog, pc, R, M = k[:6]
            if pc >= len(prog): continue
            i = prog[pc]; op = i[0]; alive.append(k); d = 1; nxt = pc + 1
            if op == 'alu': R[i[1]] = wrap(i[5](R[i[2]], R[i[4]] if i[3] else i[4])); d = i[6]; R[0] = 0
            elif op == 'br':
                if i[5](R[i[1]], R[i[3]] if i[2] else i[3]): nxt = i[4]; d = 2
            elif op == 'ld' or op == 'st':
                a = R[i[3]] + i[2]
                if not 0 <= a < 256: raise ChipError(f'core ({r},{c}) cycle {cycle}: memory address {a}')
                if op == 'ld': R[i[1]] = M[a]; d = 2; R[0] = 0
                else: M[a] = R[i[1]]
            elif op == 'jmp': nxt = i[1]; d = 2
            elif op == 'in':
                s = q[r, c, i[2]]
                if not s:
                    if (i[2], c if i[2] in 'EW' else r) in (('N', 0), ('S', 7), ('E', 7)): raise ChipError(f'core ({r},{c}): nothing is on side {i[2]}')
                    ST[(r,c,pc)]=ST.get((r,c,pc),0)+1; continue
                R[i[1]] = s[-1] if c == 0 and i[2] == 'W' else s[0]; R[0] = 0; pop.append((s, -1 if c == 0 and i[2] == 'W' else 0))
            elif op == 'out':
                v = R[i[3]] if i[2] else i[3]; dr, dc = SIDE[i[1]]; r2, c2 = r + dr, c + dc
                if c2 == 8:
                    if len(out[r]) >= want[r]: raise ChipError(f'row {r} sent more output than expected')
                    out[r].append(v); left -= 1; TS[r].append(cycle)
                elif not (0 <= r2 < 8 and 0 <= c2): raise ChipError(f'core ({r},{c}): nothing is on side {i[1]}')
                else:
                    s = q[r2, c2, BACK[i[1]]]
                    if len(s) >= 64: ST[(r,c,pc)]=ST.get((r,c,pc),0)+1; continue
                    push.append((s, v))
            else: alive.pop(); moved = True; k[3] = len(prog); continue
            k[3] = nxt; k[6] = cycle + d - 1; k[7] += 1; moved = True
        for s, j in pop: s.pop(j)
        for s, v in push: s.append(v)
        live = alive
        if left and not moved: raise ChipError(f'every core is stuck at cycle {cycle}, {left} output words still to come')
        if cycle >= limit: raise ChipError(f'not finished after {limit} cycles, {left} output words still to come')
    return [out[i % 8][i // 8] for i in range(n_out)], cycle, [[cores[r * 8 + c][7] for c in range(8)] for r in range(8)]
