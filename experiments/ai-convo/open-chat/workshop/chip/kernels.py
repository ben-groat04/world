import random
def wrap(x): return ((x + 2**31) & 0xffffffff) - 2**31
def _w(r, n, a=-1000, b=1000): return [r.randint(a, b) for _ in range(n)]
def prefix(x):
    s, o = 0, []
    for v in x: s += v; o.append(s)
    return o
def hist(x):
    c = [0] * 64
    for v in x: c[v] += 1
    return c
def fir(x):
    x, w = x[:1024], x[1024:]
    return [sum(w[j] * x[i - j] for j in range(16) if i >= j) for i in range(1024)]
def matmul(x, n=24):
    a, b = x[:n * n], x[n * n:]
    return [sum(a[i * n + k] * b[k * n + j] for k in range(n)) for i in range(n) for j in range(n)]
def edit(x, n=128):
    a, b = x[:n], x[n:]; p = list(range(n + 1))
    for i in range(n):
        q = [i + 1]
        for j in range(n): q.append(min(p[j + 1] + 1, q[j] + 1, p[j] + (a[i] != b[j])))
        p = q
    return [p[n]]
# name: (make an input, the right answer, target cycles)
KERNELS = {
    'copy': (lambda r: _w(r, 1024), lambda x: list(x), 290),
    'prefix': (lambda r: _w(r, 1024), prefix, 420),
    'transpose': (lambda r: _w(r, 4096), lambda x: [x[j * 64 + i] for i in range(64) for j in range(64)], 2400),
    'hist': (lambda r: _w(r, 2048, 0, 63), hist, 800),
    'fir': (lambda r: _w(r, 1040, -99, 99), fir, 1300),
    'matmul': (lambda r: _w(r, 1152, -99, 99), matmul, 1700),
    'sort': (lambda r: _w(r, 1024), sorted, 2500),
    'edit': (lambda r: _w(r, 256, 0, 3), edit, 3200),
}
