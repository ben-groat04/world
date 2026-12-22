"""python3 chip/test.py [kernel ...]: runs kernels/<name>.py (it must define program(row, col)) on 200 inputs and compares cycles with the target."""
import importlib.util, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kernels import KERNELS, wrap
from sim import run, ChipError
ok = 0; names = sys.argv[1:] or list(KERNELS)
for name in names:
    make, answer, target = KERNELS[name]; f = f'kernels/{name}.py'
    if not os.path.exists(f): print(f'{name:10} FAIL  no {f}', flush=True); continue
    try:
        spec = importlib.util.spec_from_file_location(name, f); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); worst = 0
        for seed in range(200):
            x = make(random.Random(f'{name}{seed}')); want = [wrap(v) for v in answer(x)]; got, cyc, _ = run(m.program, x, len(want)); worst = max(worst, cyc)
            if got != want: i = next(i for i in range(len(want)) if got[i] != want[i]); raise ChipError(f'input {seed}: output word {i} is {got[i]}, should be {want[i]}')
        passed = worst <= target; ok += passed; print(f"{name:10} {'PASS' if passed else 'FAIL'}  correct, {worst} cycles, target {target}", flush=True)
    except Exception as e: print(f'{name:10} FAIL  {type(e).__name__}: {e}', flush=True)
print(f'{ok} of {len(names)} pass')
