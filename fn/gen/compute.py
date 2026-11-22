"""compute.py -- run every numerical task of the F_n paper once and cache it in ../data/cache.json.

    python3 -I gen/compute.py            # compute what is missing (parallel)
    python3 -I gen/compute.py --force    # recompute everything

The paper generator (paper.py) only reads the cache, so the PDF rebuild is fast."""
import json, os, sys, time
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
CACHE = os.path.join(HERE, '..', 'data', 'cache.json')

ODD_REAL = list(range(3, 60, 2)) + [69, 79, 89, 99, 119]
BOETT = list(range(2, 91)) + [100, 120, 140, 160, 200, 250, 300, 400, 600, 800, 1000]
KN_REF = list(range(2, 13))
KN_ONE = [14, 16, 20]
BRANCH = list(range(2, 17)) + [20, 24, 30, 40]
FIXED = list(range(2, 41))
SCALED = [20, 40, 80, 160]
REF_PARAMS = [dict(Y0=20.0, M=36.0), dict(Y0=24.0, M=42.0), dict(Y0=20.0, M=36.0, hfine=0.125),
              dict(Y0=20.0, M=36.0, m=20)]


def tasks():
    t = []
    t += [('real', n) for n in ODD_REAL]
    t += [('boett', n) for n in BOETT]
    t += [('kn', n, i) for n in KN_REF for i in range(len(REF_PARAMS))]
    t += [('kn', n, 0) for n in KN_ONE]
    t += [('branch', n) for n in BRANCH]
    t += [('fixed', n) for n in FIXED]
    t += [('scaled', n) for n in SCALED]
    return t


def key(t):
    return ':'.join(str(a) for a in t)


def run(t):
    try:
        return _run(t)
    except Exception as e:                      # keep going; the task is retried on the next run
        return key(t), dict(error=repr(e), secs=0)


def _run(t):
    import mpmath as mp
    import fnlib
    t0 = time.time()
    kind, n = t[0], t[1]
    if kind == 'real':
        mp.mp.dps = 40 + n // 2
        p, d, lam, h = fnlib.half_real_end(n)
        mp.mp.dps = 50 + n // 2                      # precision check at higher dps
        p2, d2, lam2, h2 = fnlib.half_real_end(n)
        out = dict(p=str(p2), d=str(d2), lam=str(lam2), h=str(h2), hcheck=float(abs(h - h2)))
    elif kind == 'boett':
        mp.mp.dps = 30
        out = dict(h=str(fnlib.half_boettcher(n)))
    elif kind == 'kn':
        out = fnlib.kneser_type(n, **REF_PARAMS[t[2]])
    elif kind == 'branch':
        out = fnlib.branch_test(n)
    elif kind == 'fixed':
        mp.mp.dps = 40 + 2 * n
        L = fnlib.exp_fixed_points(1)[0]
        q = fnlib.upper_fixed_point(n)
        R = mp.nsum(lambda k: L ** k / mp.factorial(k), [n + 1, mp.inf])
        pred = R / (L - 1)
        lam = q - q ** n / mp.factorial(n)
        out = dict(q=[str(mp.re(q)), str(mp.im(q))], err=float(abs(q - L)), pred=float(abs(pred)),
                   pred_vec=float(abs(q - L - pred) / abs(pred)), lam=[str(mp.re(lam)), str(mp.im(lam))],
                   lam_check=float(abs(lam - fnlib.F(n - 1, q))))
    elif kind == 'scaled':
        mp.mp.dps = 60 if n <= 80 else 120
        if n <= 80:
            fps = fnlib.fixed_points(n)
        else:                                   # scaled polynomial F_n(nw) - nw: far better conditioned
            co = [mp.mpf(n) ** k / mp.factorial(k) for k in range(n + 1)]
            co[1] -= n
            ws = mp.polyroots(co[::-1], maxsteps=4000, extraprec=300)
            fps = [w * n for w in ws]
            assert max(abs(fnlib.F(n, p) - p) / max(1, abs(p) ** n / mp.factorial(n)) for p in fps) < mp.mpf(10) ** -30
        Lk = fnlib.exp_fixed_points(40)
        Lk = Lk + [mp.conj(l) for l in Lk]
        near = [p for p in fps if min(abs(p - l) for l in Lk) < mp.mpf('1e-3')]
        def gap(w):
            a = sorted([mp.re(w), mp.log(abs(w)) + 1, mp.mpf(0)])
            return float(a[2] - a[1])
        out = dict(w=[[float(mp.re(p / n)), float(mp.im(p / n))] for p in fps], near=len(near),
                   maxgap=max(gap(p / n) for p in fps), meangap=sum(gap(p / n) for p in fps) / n)
    out['secs'] = round(time.time() - t0, 1)
    return key(t), out


def main():
    force = '--force' in sys.argv
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    os.environ.setdefault('OMP_NUM_THREADS', '1')
    os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
    cache = {}
    if os.path.exists(CACHE) and not force:
        cache = json.load(open(CACHE))
    todo = [t for t in tasks() if key(t) not in cache]
    # slowest first
    weight = lambda t: (t[1] if t[0] in ('real', 'boett') else 0) + (500 if t[0] == 'kn' else 0)
    todo.sort(key=weight, reverse=True)
    print(f"{len(todo)} tasks to run", flush=True)
    with Pool(int(os.environ.get('JOBS', '10'))) as pool:
        for k, out in pool.imap_unordered(run, todo):
            if 'error' in out:
                print(f"  FAILED {k}: {out['error']}", flush=True)
                continue
            cache[k] = out
            json.dump(cache, open(CACHE + '.tmp', 'w'), indent=0)
            os.replace(CACHE + '.tmp', CACHE)
            print(f"  done {k} ({out['secs']} s)", flush=True)


if __name__ == '__main__':
    main()
