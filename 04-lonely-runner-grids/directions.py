"""Finite part of the lower bound in all primitive directions, sides 2 through 10."""
from functools import lru_cache
from math import gcd
import argparse
import json
from pathlib import Path
from verify import polygons


@lru_cache(None)
def nearest(k, r, m_mod, n_mod):
    size = k*r
    return min(min(t, size-t) for a,b,_ in polygons(k,r)
               for t in [(m_mod*b-n_mod*a) % size])


def witness(v, target):
    # Return a verifiable rational time, numerator first. A failure aborts.
    for den in range(target, 0, -1):
        if all(x % den for x in v):
            return 1, den
    for den in range(target+1, 2*max(v)+1):
        least = (den+target-1)//target
        for num in range(1, den//2+1):
            if all(least <= (num*x)%den <= den-least for x in v):
                return num, den
    raise AssertionError(v)


def check(k,r,records,rebuild):
    size = k*r
    d = k+(2*k-1)*(r-1)
    cutoff = lambda width: max(2*width, (width*size*d)//(2*(d-size)))
    snapped = modular = 0
    used = set()
    for m in range(1,cutoff(r-1)+1):
        for n in range(1,cutoff(k-1)+1):
            if gcd(m,n)!=1 or (m<r and n<k):
                continue
            z = nearest(k,r,m%size,n%size)
            generic = n>2*(k-1) or m>2*(r-1)
            if generic and (z*(k-1)*d <= n*(d-size) or z*(r-1)*d <= m*(d-size)):
                snapped += 1
                continue
            v = {abs(i*m+j*n) for i in range(1-k,k) for j in range(1-r,r)} - {0}
            target = len(v)+1
            if rebuild:
                records[m,n] = witness(v,target)
            num,den = records[m,n]
            assert 0 < num < den
            assert all(target * min(num*x%den, -num*x%den) >= den for x in v)
            used.add((m,n))
            modular += 1
    assert used == set(records)
    return snapped, modular


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuild", action="store_true", help="regenerate the finite witness archive")
    rebuild = parser.parse_args().rebuild
    path = Path(__file__).with_name("witnesses.json")
    archive = {} if rebuild else json.loads(path.read_text(encoding="utf8"))
    total = [0,0]
    for r in range(2,11):
        row = []
        for k in range(2,r+1):
            key = f"{k}x{r}"
            records = {(m,n):(u,h) for m,n,u,h in archive.get(key, [])}
            row.append(check(k,r,records,rebuild))
            if rebuild:
                archive[key] = [[m,n,u,h] for (m,n),(u,h) in sorted(records.items())]
        print("Longer side", r, "phase:", sum(s for s,m in row), "explicit:", sum(m for s,m in row))
        for s,m in row:
            total[0] += s
            total[1] += m
    print("Totals (phase adjustment, explicit time):", *total)
    assert total == [3444132, 4045]
    if rebuild:
        path.write_text(json.dumps(archive, separators=(",",":"))+"\n",encoding="utf8")
