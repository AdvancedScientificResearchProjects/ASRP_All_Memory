"""Exact binomial design for independent aggregate blocks. No external inputs."""
from math import comb
from fractions import Fraction as F

# Proposed minimum win rates, in percent. Design points are 10 pp away.
BOUND = dict(daat=60, synchrony=60, induction=60, inspira=60, gfs=60,
             gms=65, art=65, neuro=65, ecp=60, qtdsa=65)
TAIL = F(1, 40*len(BOUND))  # .05 / (two directions x family size)
TARGET = F(4,5)


def weights(n, pct):
    """Integer probability numerators with common denominator 100**n."""
    a = (100-pct)**n
    yield a
    for k in range(n):
        a, rem = divmod(a*(n-k)*pct, (k+1)*(100-pct))
        assert not rem
        yield a


def cutoff(n, pct):
    mass = 0
    for k, w in enumerate(weights(n, pct)):
        mass += w
        if mass*TAIL.denominator > 100**n*TAIL.numerator:
            return k-1
    raise AssertionError


def cdf(n, pct, k):
    return F(sum(w for i,w in enumerate(weights(n,pct)) if i<=k), 100**n)


def design(p):
    for n in range(1, 5001):
        lo = cutoff(n,p)
        hi = n-cutoff(n,100-p)
        if lo<0 or hi>n:
            continue
        down = cdf(n,p-10,lo)
        up = cdf(n,90-p,n-hi)
        if min(down,up) >= TARGET:
            assert cdf(n,p,lo)<=TAIL<cdf(n,p,lo+1)
            assert cdf(n,100-p,n-hi)<=TAIL<cdf(n,100-p,n-hi+1)
            return n,lo,hi,down,up
    raise ValueError("No feasible design in search range")


def report():
    yield "bound_pct\tlow_pct\thigh_pct\tn\tbelow_max\tabove_min\tpower_down\tpower_up\ttail_budget\tcards"
    for p in sorted(set(BOUND.values())):
        n,l,h,d,u = design(p)
        yield f"{p}\t{p-10}\t{p+10}\t{n}\t{l}\t{h}\t{float(d):.6f}\t{float(u):.6f}\t{float(TAIL):.6f}\t"+",".join(k for k,v in BOUND.items() if v==p)


def arithmetic():
    # Inputs from published summaries and sensitivity estimates identified in each card.
    yield "card\tcalculation\tvalue"
    rows = [('density','100*(205/112-1)',100*(F(205,112)-1)),
            ('density','100*((226+191)/(95+128)-1)',100*(F(226+191,95+128)-1)),
            ('density','50*(226/95+191/128-2)',50*(F(226,95)+F(191,128)-2)),
            ('morphology','-7.6-min(-12.7,-6.1)',F(-76-min(-127,-61),10)),
            ('plasma','Pr(Bin(19,1/3)>=11)',F(sum(comb(19,k)*2**(19-k) for k in range(11,20)),3**19)),
            ('composition','100*(290/310-1)',100*(F(290,310)-1)),
            ('composition','100*(300/250-1)',100*(F(300,250)-1)),
            ('radish','(5+5)/(5+5)',F(5+5,5+5)),
            ('frames','round(0.002372952,3)',round(F(2372952,10**9),3)),
            ('frames','(34+18)',34+18),
            ('artifact','0.8912-0.9870',F(8912-9870,10000)),
            ('motifs','(10/5)/(4/8)',F(10,5)/F(4,8)),
            ('lucidity','100*(0.238-0.378)',100*F(238-378,1000)),
            ('induction','100*7/18',100*F(7,18)),
            ('percentages','32.00-27.6',F(320-276,10))]
    for key, calc, value in rows:
        yield f'{key}\t{calc}\t{float(value):.8f}'


if __name__ == '__main__':
    import sys
    assert list(weights(3,50))==[125000,375000,375000,125000]
    assert sum(weights(21,65))==100**21
    assert cdf(4,50,1)==F(5,16)
    print('\n'.join(arithmetic() if '--audit' in sys.argv else report()))
