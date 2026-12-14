"""Exact probability spectra and approximation rank."""
from fractions import Fraction as F
from math import isqrt


def collision(p):
    return sum(x*x for x in p)


def retained_rank(p, error_squared=F(1,10000)):
    if not 0 <= error_squared < 1 or any(x<0 for x in p) or sum(p)!=1:
        raise ValueError('normalized nonnegative spectrum and 0 <= error_squared < 1 required')
    total = F(0)
    for k, x in enumerate(sorted(p, reverse=True),1):
        total += x
        if total >= 1-error_squared:
            return k
    raise AssertionError('unreachable')


def moment_matched_family(m):
    """Rational example when m(m-1)/2 is a perfect square, m >= 2."""
    if m < 2:
        raise ValueError('m >= 2 required')
    q = isqrt(m*(m-1)//2)
    if q*q != m*(m-1)//2:
        raise ValueError('m(m-1)/2 must be square')
    b = F(1+q,2*(m+1))
    tail = F(1,2)-b
    return [F(1,2),F(1,4),F(1,4)]+[F(0)]*(m-1), [F(1,2),b]+[tail/m]*m


def topk_bound_squared(p,k):
    """Exact check of dimension-aware Cauchy-Schwarz bound."""
    n=len(p)
    if not 1<=k<n or sum(p)!=1 or any(x<0 for x in p):
        raise ValueError('invalid spectrum or k')
    t=sum(sorted(p, reverse=True)[:k])
    return (t-F(k,n))**2 <= F(k*(n-k),n)*(collision(p)-F(1,n))
