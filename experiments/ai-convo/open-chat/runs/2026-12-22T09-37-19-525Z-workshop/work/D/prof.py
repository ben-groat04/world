import sys, random
sys.path.insert(0, '/work/chip')
from kernels import KERNELS
from sim import run
import importlib.util
spec = importlib.util.spec_from_file_location('h', sys.argv[1]); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
make, answer, target = KERNELS['hist']
x = make(random.Random('hist0'))
got, cyc, busy = run(m.program, x, 64)
print(cyc, got == answer(x))
for r in busy: print(r)
