"""Exact certificates for rectangular difference speeds. Python 3.9+, stdlib."""
from fractions import Fraction as F
from itertools import combinations, product
from functools import lru_cache
from math import gcd


def speeds(k, r, n):
    return sorted(set(range(1, k)) | {j*n+i for j in range(1, r)
                                       for i in range(1-k, k)})


def score(v, p, d):
    return F(min(min((p*x) % d, (-p*x) % d) for x in v), d)


def modular(k, r, n):
    q = n // k
    largest = (r-1)*n + k-1
    h = q + (largest+1)//k
    return h, k*h-1


def direct(v):
    # Opposite active slopes meet at times j/(a+b), including the apex a=b.
    best = F(0)
    for den in {a+b for a in v for b in v}:
        for num in range(1, den//2+1):
            best = max(best, score(v, num, den))
    return best


@lru_cache(None)
def polygons(k, r):
    points = list(product(range(k), range(r)))
    size = k*r
    out = []
    for a,b in product(range(size), repeat=2):
        rank = lambda p: (a*p[0]+b*p[1]) % size
        if len(set(map(rank,points))) != size:
            continue
        order = sorted(points,key=rank)
        edges = {(v[0]-u[0],v[1]-u[1]) for u,v in zip(order,order[1:]+order[:1])}
        vertices = set()
        for (i,j),(s,t) in combinations(edges,2):
            det = i*t-j*s
            if det:
                x,y = F(j-t,det), F(s-i,det)
                if all(i*x+j*y >= -1 for i,j in edges):
                    vertices.add((x,y))
        assert vertices
        out.append((a,b,tuple(vertices)))
    return tuple(out)


def lines(k,r,residue):
    # Reciprocal defect is a maximum of affine functions.
    size=k*r
    candidates=set()
    for a,b,vertices in polygons(k,r):
        z=(b-residue*a) % size
        if z==0:
            return None
        for x,y in vertices:
            candidates.add((size*x/z, -size*y/z))
            candidates.add((-size*x/(size-z), size*y/(size-z)))
    return candidates


def top_line(k,r,residue,start):
    candidates=lines(k,r,residue)
    if candidates is None:
        return None
    slope,offset=max(candidates)
    assert all((slope-m)*start+offset-c>=0 for m,c in candidates)
    return slope,offset


def sliced_value(k, r, m, n):
    """Best separation from the cyclic orders of regular grids."""
    size = k*r
    best = F(0)
    for a, b, vertices in polygons(k, r):
        z = (m*b - n*a) % size
        if z == 0:
            return F(1, size)
        for x, y in vertices:
            best = max(best, size*(n*x-m*y)/z, size*(m*y-n*x)/(size-z))
    return F(1, size) - 1/best


def main():
    if not __debug__:
        raise SystemExit("Enable assertions.")
    checked=0
    for k,r in product(range(2,13),repeat=2):
        for n in range(k,10*k+1):
            v=speeds(k,r,n)
            if n<=2*k-1:
                assert v==list(range(1,v[-1]+1))
            else:
                h,d=modular(k,r,n)
                assert score(v,h,d)==F(n//k,d)>=F(1,len(v)+1)
            checked+=1
    print("Parameter triples:", checked)
    row=[top_line(3,3,s,37) for s in range(9)]
    a,b,c=(F(27),F(9)),(F(27,2),F(-9,2)),(F(27,4),F(-9,2))
    assert row==[a,b,c,None,b,c,None,b,c]
    print("Residue, slope, intercept")
    for s,line in enumerate(row):
        print(s, *(line or ("exact","-")))
    mismatches=[]
    for n in range(3,164):
        line=row[n%9]
        predicted=F(1,9)-(1/(line[0]*n+line[1]) if line else 0)
        actual=direct(speeds(3,3,n))
        if predicted!=actual:
            mismatches.append((n,str(actual)))
    print("Exceptions to extending the table down to N=3:",mismatches)
    assert not mismatches
    cases = 0
    tight = []
    for n in range(3, 37):
        for m in range(1, n+1):
            if gcd(m,n) != 1:
                continue
            v = sorted({abs(i*m+j*n) for i,j in product(range(-2,3), repeat=2)} - {0})
            exact = direct(v)
            assert exact == sliced_value(3,3,m,n)
            assert exact >= F(1,len(v)+1)
            if exact == F(1,len(v)+1):
                tight.append((m,n))
            cases += 1
    assert cases == 394 and tight == [(1,3),(1,4),(1,5)]
    v = speeds(6,6,15)
    assert sliced_value(6,6,1,15) == F(2,89)
    assert direct(v) == score(v,19,88) == F(1,44)
    print("Primitive square cases:", cases, "tight:", tight)
    print("6 x 6 obstruction: regular orders 2/89, actual 1/44 at t=19/88.")


if __name__=="__main__":
    main()
