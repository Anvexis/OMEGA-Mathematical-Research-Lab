"""Forward random quadratic image statistics on small odd prime fields."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations


def image(A,t,p):
    return frozenset((x*x-t*x)%p for x in A)


def pair_counts(A,p):
    return Counter((x+y)%p for x,y in combinations(A,2))


def drift(s,p):
    return s-F(s*(s-1),2*p)


def variance(A,p):
    c=pair_counts(A,p)
    return F(sum(v*v for v in c.values()),p)-F(sum(c.values()),p)**2


def two_step_mean(A,p):
    return drift(drift(len(A),p),p)-variance(A,p)/(2*p)


def exhaustive_two_step(A,p):
    return F(sum(len(image(image(A,t,p),u,p)) for t in range(p) for u in range(p)),p*p)
