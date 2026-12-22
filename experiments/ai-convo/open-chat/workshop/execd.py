# Runs inside the sandbox. Reads {"id","who","cmd","wait"} lines on stdin, runs each command, answers {"id","out","code"} lines; code null: still running after `wait` seconds.
import json, os, resource, subprocess, sys, threading
os.makedirs('/tmp/out', exist_ok=True); lock = threading.Lock(); reply = os.fdopen(os.dup(1), 'w'); os.dup2(2, 1)
def limits(): resource.setrlimit(resource.RLIMIT_AS, (4 << 30, 4 << 30)); resource.setrlimit(resource.RLIMIT_FSIZE, (1 << 28, 1 << 28))
def work(q):
    f = f"/tmp/out/{q['who']}-{q['id']}.txt"
    try:
        with open(f, 'wb') as o: p = subprocess.Popen(['bash', '-c', q['cmd']], stdin=subprocess.DEVNULL, stdout=o, stderr=o, start_new_session=True, preexec_fn=limits, cwd='/work')
        try: code = p.wait(q['wait'])
        except subprocess.TimeoutExpired: code = None
        t = open(f, errors='replace').read(); t = t if len(t) <= 12000 else t[:4000] + f'\n[... cut, all of it is in {f} ...]\n' + t[-8000:]
        if code is None: t += f'\n[still running in the background as process {p.pid}; its output goes to {f}]'
    except Exception as e: code, t = 1, str(e)
    with lock: reply.write(json.dumps({'id': q['id'], 'out': t, 'code': code}) + '\n'); reply.flush()
    if code is None: p.wait()
for l in sys.stdin: threading.Thread(target=work, args=(json.loads(l),), daemon=True).start()
