from functools import lru_cache
# core c sees items with value >= used (items fraction (64-used)/64), owns n values: cost = 256*(3*S + 6*n/64) (cycles per row)
# (relay 3 cycles/item, owned 6 extra cycles/item)
@lru_cache(None)
def best(c, used):
    if c == 8:
        return (0, ()) if used == 64 else (10**9, ())
    S = 64 - used
    res = (10**9, ())
    for n in range(0, S + 1):
        if c < 7 and n == 0 and S > 0: pass
        cost = 256 * (3 * S / 64 + 6 * n / 64)
        if c == 7 and n != S: continue
        m, rest = best(c + 1, used + n)
        mx = max(cost, m)
        if mx < res[0]: res = (mx, (n,) + rest)
    return res
print(best(0, 0))
